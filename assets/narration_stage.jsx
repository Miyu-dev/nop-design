/**
 * narration_stage.jsx · ナレーション駆動の Stage
 *
 * ┃ 🛑 このツールを使う前に必ず読む：references/voiceover-pipeline.md
 * ┃
 * ┃ 鉄則 #1: 作品全体が 1 本の連続した動きの物語であり、独立した場面の寄せ集めではない
 * ┃          You are not making 7 slides. You are directing 1 movie.
 * ┃
 * ┃ 鉄則 #2: hero element を 1 つ選び scene をまたいで存在させ続ける。段ごとに新しいレイアウトにしない
 * ┃
 * ┃ 鉄則 #3: scene 間のハードカット（opacity 1→0/0→1）は禁止
 * ┃          morph せよ、cut するな
 * ┃
 * ┃ 失敗パターン #1（このスキルの v1 で実際に踏んだ落とし穴）：
 * ┃          Scene ごとに独立した layout + cue は fade-up + scene の切り替えは
 * ┃          ページ全体の opacity の切り替え = 音声付きの PowerPoint = 質感ゼロ
 * ┃
 * ┃ 正しいやり方：hero を <NarrationStage> の直下に置く（Scene に入れない）
 * ┃          hero の中で useNarration() を使って time/scene/cue の状態を読む
 * ┃          hero 自身が現在の時間から形を決める → scene をまたいで連続して動く
 *
 * 使い方（HTML の <script type="text/babel"> に inline で入れる）：
 *   const { NarrationStage, Scene, Cue, useNarration } = NarrationStageLib;
 *
 *   const App = () => (
 *     <NarrationStage timeline={TIMELINE} audioSrc="voiceover.mp3"
 *                     width={1920} height={1080}>
 *       <Scene id="intro">
 *         <h1>token とは何か</h1>
 *         <Cue id="question">
 *           {(triggered) => triggered && <p>↑ これが問い</p>}
 *         </Cue>
 *       </Scene>
 *       <Scene id="token-2">
 *         <Cue id="split">
 *           {(triggered, progress) => (
 *             <div style={{opacity: triggered ? 1 : 0.3}}>...</div>
 *           )}
 *         </Cue>
 *       </Scene>
 *     </NarrationStage>
 *   );
 *
 * 時間の出どころ（自動で 2 つから 1 つを選ぶ）：
 *   - 動画の収録モード（window.__recording === true）：window.__time を使う（外部の driver がフレームを進める）
 *   - ライブ再生モード：<audio> の currentTime を使う（ユーザーが再生を押したとき音声と厳密に同期）
 *
 * render-video.js との互換：
 *   - tick の最初のフレームで window.__ready = true を設定
 *   - 収録時は window.__recording を検出し、audio を再生せず window.__time を使う
 *   - window.__totalDuration を公開し、driver が総フレーム数を計算できるようにする
 *
 * 依存：React 18 + ReactDOM 18 + Babel standalone（animations.jsx と同じ）
 */

const NarrationStageLib = (() => {
  const NarrationContext = React.createContext({
    time: 0,
    scene: null,
    sceneTime: 0,
    isCueTriggered: () => false,
    cueProgress: () => 0,
  });

  /**
   * メインのコンポーネント：timeline + audio を受け取り、context を提供
   *
   * Props:
   *   timeline       timeline.json のオブジェクト（必須）
   *   audioSrc       voiceover.mp3 のパス（必須）
   *   width/height   Stage のサイズ、既定は 1920x1080
   *   background     既定は '#0e0e0e'
   *   controls       下部の再生バーを表示するか、既定は true
   *   children       アニメーションの内容（<Scene>/<Cue> で組み立てる）
   */
  function NarrationStage({
    timeline,
    audioSrc,
    width = 1920,
    height = 1080,
    background = '#0e0e0e',
    controls = true,
    children,
  }) {
    const audioRef = React.useRef(null);
    const [time, setTime] = React.useState(0);
    const [playing, setPlaying] = React.useState(false);
    const recording = typeof window !== 'undefined' && window.__recording === true;

    // render-video.js に公開
    React.useEffect(() => {
      if (typeof window === 'undefined') return;
      window.__totalDuration = timeline.totalDuration;
      window.__ready = true;
    }, [timeline.totalDuration]);

    // 時間の tick
    React.useEffect(() => {
      let raf;
      if (recording) {
        // Seek-render（render-video-seek.js が window.__seekRender を注入）：自走の時計を止め、
        // 外部の window.__seek(t) で 1 フレームずつ進める。どのフレームも決定的な seek で、rAF は起動しない。
        if (typeof window !== 'undefined' && window.__seekRender) {
          window.__seek = (t) => setTime(Math.min(t, timeline.totalDuration));
          return;
        }
        // 収録モード：rAF の wall-clock で 0 から自走
        // render-video.js との互換（アニメーションの自然な進行 + window.__seek でのリセットに依存）
        let startedAt = null;
        const tick = (now) => {
          if (startedAt === null) startedAt = now;
          setTime(Math.min((now - startedAt) / 1000, timeline.totalDuration));
          raf = requestAnimationFrame(tick);
        };
        raf = requestAnimationFrame(tick);
        // __seek を公開し、render-video.js が ready の後に __seek(0) でリセットできるようにする
        if (typeof window !== 'undefined') {
          window.__seek = (t) => {
            startedAt = performance.now() - t * 1000;
            setTime(t);
          };
        }
      } else {
        // ライブ再生モード：audio.currentTime に追従
        const tick = () => {
          if (audioRef.current && !audioRef.current.paused) {
            setTime(audioRef.current.currentTime);
          }
          raf = requestAnimationFrame(tick);
        };
        tick();
      }
      return () => cancelAnimationFrame(raf);
    }, [recording, timeline.totalDuration]);

    // 現在の scene
    const currentScene = React.useMemo(() => {
      if (!timeline.scenes) return null;
      // start <= time < end の段を探す。最後の段は end まで保つ
      for (let i = 0; i < timeline.scenes.length; i++) {
        const s = timeline.scenes[i];
        const next = timeline.scenes[i + 1];
        if (time >= s.start && (!next || time < next.start)) return s;
      }
      return timeline.scenes[0];
    }, [time, timeline.scenes]);

    const sceneTime = currentScene ? Math.max(0, time - currentScene.start) : 0;

    // cue の状態を探す（absoluteTime で比較するので、scene をまたいでも引ける）
    const allCues = React.useMemo(() => {
      const map = {};
      for (const s of timeline.scenes || []) {
        for (const c of s.cues || []) {
          map[c.id] = c;
        }
      }
      return map;
    }, [timeline.scenes]);

    const isCueTriggered = React.useCallback(
      (cueId) => {
        const c = allCues[cueId];
        if (!c) return false;
        return time >= c.absoluteTime;
      },
      [allCues, time],
    );

    /** 発火後の秒数で 0→1、>1 の後は 1 を保つ。cue の後のフェードインのアニメーションに使う */
    const cueProgress = React.useCallback(
      (cueId, ramp = 0.5) => {
        const c = allCues[cueId];
        if (!c) return 0;
        const dt = time - c.absoluteTime;
        if (dt <= 0) return 0;
        if (dt >= ramp) return 1;
        return dt / ramp;
      },
      [allCues, time],
    );

    const ctx = { time, scene: currentScene, sceneTime, isCueTriggered, cueProgress, timeline };

    // play/pause/seek の操作
    const handlePlayPause = () => {
      if (!audioRef.current) return;
      if (audioRef.current.paused) {
        audioRef.current.play();
        setPlaying(true);
      } else {
        audioRef.current.pause();
        setPlaying(false);
      }
    };

    const handleSeek = (e) => {
      if (!audioRef.current) return;
      const t = parseFloat(e.target.value);
      audioRef.current.currentTime = t;
      setTime(t);
    };

    const handleAudioEnded = () => setPlaying(false);

    return (
      <NarrationContext.Provider value={ctx}>
        <div
          style={{
            position: 'relative',
            width,
            height,
            background,
            overflow: 'hidden',
            color: '#fff',
            fontFamily: '-apple-system, BlinkMacSystemFont, "Hiragino Sans", sans-serif',
          }}
        >
          {children}
        </div>
        {!recording && (
          <audio
            ref={audioRef}
            src={audioSrc}
            preload="auto"
            onEnded={handleAudioEnded}
          />
        )}
        {!recording && controls && (
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: 12,
              padding: '12px 16px',
              background: '#1a1a1a',
              color: '#ddd',
              fontFamily: 'monospace',
              fontSize: 13,
              width,
              boxSizing: 'border-box',
            }}
          >
            <button
              onClick={handlePlayPause}
              style={{
                padding: '6px 14px',
                background: '#fff',
                color: '#000',
                border: 0,
                borderRadius: 4,
                cursor: 'pointer',
                fontWeight: 600,
              }}
            >
              {playing ? '❚❚ Pause' : '▶ Play'}
            </button>
            <input
              type="range"
              min={0}
              max={timeline.totalDuration}
              step={0.01}
              value={time}
              onChange={handleSeek}
              style={{ flex: 1 }}
            />
            <span style={{ minWidth: 110, textAlign: 'right' }}>
              {time.toFixed(2)} / {timeline.totalDuration.toFixed(2)}s
            </span>
            <span
              style={{
                padding: '4px 10px',
                background: '#2a2a2a',
                borderRadius: 4,
                minWidth: 100,
                textAlign: 'center',
              }}
            >
              {currentScene ? currentScene.id : '—'}
            </span>
          </div>
        )}
      </NarrationContext.Provider>
    );
  }

  /**
   * Scene のラッパー：指定した scene id がアクティブなときだけ children を描画
   *
   * Props:
   *   id        scene id（timeline.scenes[].id に対応）
   *   children  描画する内容。ReactNode か (sceneTime, sceneInfo) => ReactNode
   *   keepMounted 既定は false。true にすると常にマウントしたまま visibility だけを切り替える（アニメーションの連続性が必要なときに使う）
   */
  function Scene({ id, children, keepMounted = false }) {
    const { scene, sceneTime } = React.useContext(NarrationContext);
    const isActive = scene && scene.id === id;
    if (!isActive && !keepMounted) return null;
    const content = typeof children === 'function' ? children(sceneTime, scene) : children;
    return (
      <div
        style={{
          position: 'absolute',
          inset: 0,
          opacity: isActive ? 1 : 0,
          pointerEvents: isActive ? 'auto' : 'none',
          transition: keepMounted ? 'opacity 0.2s' : undefined,
        }}
      >
        {content}
      </div>
    );
  }

  /**
   * Cue のラッパー：cue の発火状態を監視
   *
   * Props:
   *   id        cue id（timeline.scenes[].cues[].id に対応）
   *   ramp      cue の発火後に progress が 0→1 になる ramp の長さ（秒）、既定は 0.5
   *   children  関数でなければならない：(triggered: bool, progress: 0-1) => ReactNode
   */
  function Cue({ id, ramp = 0.5, children }) {
    const { isCueTriggered, cueProgress } = React.useContext(NarrationContext);
    const triggered = isCueTriggered(id);
    const progress = cueProgress(id, ramp);
    return children(triggered, progress);
  }

  /** Hook：カスタムのコンポーネントの中で narration の状態を直接取る */
  function useNarration() {
    return React.useContext(NarrationContext);
  }

  /**
   * splitChunkToLines · ひとまとまりの文を句読点で ≤maxLen 字の短い行に切る
   *
   * 字幕の表示に使う——動画サイトの字幕は 1 行 ≤12 字が読みやすいのが目安。この関数は：
   * 1. まず強い句読点（。！？\n）で文を切り、句点をまたいで切らない
   * 2. 各文が ≤ maxLen ならそのまま使い、そうでなければ弱い句読点（，、；：）で切って結合
   * 3. 和欧混在：英字/数字は見た目の幅を 0.5 字として数える
   * 4. 最後の手段で強制的に切る（まれ：句読点の 1 区切りが maxLen を超える）
   *
   * @param text   元の文
   * @param maxLen 1 行の最大の見た目の長さ、既定は 13（≈12 字 + 句読点 1 つ）
   * @returns 切り終えた字幕の行の配列
   */
  function visualLen(s) {
    let n = 0;
    for (const ch of s) n += /[a-zA-Z0-9 .,'":;\-]/.test(ch) ? 0.5 : 1;
    return n;
  }
  function splitChunkToLines(text, maxLen = 13) {
    const lines = [];
    const sentences = [];
    let buf = '';
    for (const ch of text) {
      buf += ch;
      if ('。！？\n'.includes(ch)) { if (buf.trim()) sentences.push(buf.trim()); buf = ''; }
    }
    if (buf.trim()) sentences.push(buf.trim());
    for (const sent of sentences) {
      if (visualLen(sent) <= maxLen) { lines.push(sent); continue; }
      const parts = [];
      let pbuf = '';
      for (const ch of sent) {
        pbuf += ch;
        if ('，、；：'.includes(ch)) { parts.push(pbuf); pbuf = ''; }
      }
      if (pbuf) parts.push(pbuf);
      let merged = '';
      for (const p of parts) {
        if (visualLen(merged) + visualLen(p) <= maxLen) merged += p;
        else { if (merged) lines.push(merged); merged = p; }
      }
      if (merged) {
        if (visualLen(merged) <= maxLen) lines.push(merged);
        else {
          let hbuf = '';
          for (const ch of merged) { hbuf += ch; if (visualLen(hbuf) >= maxLen) { lines.push(hbuf); hbuf = ''; } }
          if (hbuf) lines.push(hbuf);
        }
      }
    }
    return lines.filter(l => l.trim());
  }

  /**
   * Subtitles · 動画サイト風の字幕コンポーネント（白い光のにじみに濃い墨の文字、背景なし、chunks の時間で表示）
   *
   * 現在の scene.chunks からアクティブな chunk を自動で取り、splitChunkToLines で短い行に切り、
   * 字数の比率で chunk の時間の窓を各行に割り当てて表示する。
   *
   * 必須：timeline.scenes[].chunks[]（narrate-pipeline.mjs が既定で出力済み）
   *
   * Props（既定のスタイルを上書きできる）：
   *   bottom    下端からのピクセル、既定は 90（端に貼り付けない）
   *   fontSize  文字サイズ、既定は 32
   *   color     文字色、既定は濃い墨 #1a1a1a（淡い紙の白の地向け）
   *   haloColor 光のにじみの色、既定は rgba(245,241,232,0.9)（#f5f1e8 の地向け）
   *   maxLen    1 行の最大の見た目の長さ、既定は 13
   *
   * 暗い地の場面：color を '#fff'、haloColor を 'rgba(0,0,0,0.85)' に変えればよい。
   *
   * カラオケモード（文字単位のハイライト。timeline の chunks に words が必要——narrate-pipeline.mjs が既定で出力）：
   *   karaoke       true で有効、既定は false。行全体を表示し、読み上げた文字から色が変わる
   *   karaokeColor  読み上げ済みの文字の色、既定はブランドのオレンジ '#e8590c'
   *   chunk に words のデータがないときは通常の chunk モードに自動で戻るので、呼び出し側で判定しなくてよい。
   *   注意：words はテキスト正規化（TN）後の文（"2025"→"にせんにじゅうご"）で、カラオケの行は words から直接組み立てるので、
   *   ハイライトと発音が厳密にそろう（chunk.text の元の文とは違うことがある）。
   */
  function splitWordsToLines(words, maxLen = 13) {
    // 文字単位のタイムスタンプの token を貪欲に ≤maxLen の行に詰める。強い句読点（。！？）の後は必ず改行し、句点をまたがない
    const lines = [];
    let cur = [];
    let curLen = 0;
    for (const w of words) {
      const wLen = visualLen(w.text);
      if (cur.length > 0 && curLen + wLen > maxLen) { lines.push(cur); cur = []; curLen = 0; }
      cur.push(w);
      curLen += wLen;
      if (/[。！？]\s*$/.test(w.text)) { lines.push(cur); cur = []; curLen = 0; }
    }
    if (cur.length > 0) lines.push(cur);
    return lines;
  }

  function Subtitles({ bottom = 90, fontSize = 32, color = '#1a1a1a', haloColor = 'rgba(245,241,232,0.9)', maxLen = 13, karaoke = false, karaokeColor = '#e8590c' } = {}) {
    const { time, scene } = React.useContext(NarrationContext);
    if (!scene || !scene.chunks) return null;
    const active = scene.chunks.find(c => time >= c.absoluteStart && time < c.absoluteEnd);
    if (!active) return null;

    // —— カラオケモード：行全体を表示 + 1 文字ずつハイライト（読んだら即座に色が変わる、CSS transition なし、seek のレンダリングが決定的）——
    if (karaoke && active.words && active.words.length > 0) {
      const wordLines = splitWordsToLines(active.words, maxLen);
      let activeWLine = wordLines[0];
      for (const ln of wordLines) {
        if (time >= ln[0].absoluteStart) activeWLine = ln;
        else break;
      }
      const lineStart = activeWLine[0].absoluteStart;
      const lineProg = Math.max(0, Math.min(1, (time - (lineStart - 0.15)) / 0.15)); // 行は 0.15s 前からフェードイン
      return React.createElement('div', {
        style: { position: 'absolute', left: 0, right: 0, bottom, display: 'flex', justifyContent: 'center', pointerEvents: 'none', zIndex: 50 },
      }, React.createElement('div', {
        key: lineStart,
        style: {
          fontFamily: '"Hiragino Sans", "Noto Sans JP", -apple-system, sans-serif',
          fontSize, fontWeight: 600,
          letterSpacing: '0.04em', lineHeight: 1.2, textAlign: 'center',
          textShadow: `0 0 6px ${haloColor}, 0 0 12px ${haloColor}, 0 1px 2px rgba(255,255,255,0.5)`,
          opacity: lineProg, transform: `translateY(${(1 - lineProg) * 4}px)`,
        },
      }, activeWLine.map((w, i) => React.createElement('span', {
        key: i,
        style: { color: time >= w.absoluteStart ? karaokeColor : color },
      }, w.text))));
    }

    // —— 通常の chunk モード（元の挙動のまま）——
    const lines = splitChunkToLines(active.text, maxLen);
    if (lines.length === 0) return null;
    const totalLen = lines.reduce((s, l) => s + visualLen(l), 0);
    const chunkDur = active.absoluteEnd - active.absoluteStart;
    let acc = active.absoluteStart;
    let activeLine = lines[lines.length - 1];
    let lineStart = active.absoluteStart;
    for (const line of lines) {
      const dur = (visualLen(line) / totalLen) * chunkDur;
      if (time < acc + dur) { activeLine = line; lineStart = acc; break; }
      acc += dur;
    }
    const lineProg = Math.min(1, (time - lineStart) / 0.15);
    return React.createElement('div', {
      style: { position: 'absolute', left: 0, right: 0, bottom, display: 'flex', justifyContent: 'center', pointerEvents: 'none', zIndex: 50 },
    }, React.createElement('div', {
      key: lineStart,
      style: {
        fontFamily: '"Hiragino Sans", "Noto Sans JP", -apple-system, sans-serif',
        fontSize, fontWeight: 600, color,
        letterSpacing: '0.04em', lineHeight: 1.2, textAlign: 'center',
        textShadow: `0 0 6px ${haloColor}, 0 0 12px ${haloColor}, 0 1px 2px rgba(255,255,255,0.5)`,
        opacity: lineProg, transform: `translateY(${(1 - lineProg) * 4}px)`,
      },
    }, activeLine));
  }

  /**
   * useSceneFade · scene 内の補助要素を柔らかくフェードイン/アウトする helper
   *
   * 鉄則の 2 つ目は scene 間のハードカットを禁じる——だが scene 内の補助要素（データのカード、引用のブロック）は
   * cue が発火すると既定で scene の終わりまで表示され続ける。フェードアウトしないと、この段を離れて次の段に入るとき
   * これらの要素が唐突に残るか一瞬で消える。この hook は [登場のフェードイン → hold → 退場のフェードアウト] の統一した柔らかい切り替えを提供する。
   *
   * 使い方（op を補助要素の opacity に掛ける）：
   *   const op = useSceneFade('md-side', 0.6, 0.8);  // 入り 0.6s、出 0.8s
   *   <Cue id="agents-md">{(t, p) => (
   *     <div style={{ opacity: op * p }}>...</div>
   *   )}</Cue>
   *
   * こうするとデータのカードは md-side の段の開始から 0.6s でフェードインし、段の終わりの 0.8s 前からフェードアウトを始め、
   * 次の段の補助要素のフェードインと overlap して、画面にハードカットが出ない。
   *
   * @param sceneId  scene id
   * @param fadeIn   登場のフェードインの秒数（既定 0.5）
   * @param fadeOut  退場のフェードアウトの秒数（既定 0.5）
   * @returns 0-1 の不透明度の倍率
   */
  function useSceneFade(sceneId, fadeIn = 0.5, fadeOut = 0.5) {
    const { time, timeline } = React.useContext(NarrationContext);
    if (!timeline) return 0;
    const s = timeline.scenes.find(x => x.id === sceneId);
    if (!s) return 0;
    const inT = (time - s.start) / fadeIn;
    const outT = (s.end - time) / fadeOut;
    const v = Math.min(1, Math.min(inT, outT));
    return Math.max(0, v);
  }

  return { NarrationStage, Scene, Cue, useNarration, useSceneFade, Subtitles, splitChunkToLines, splitWordsToLines };
})();

if (typeof window !== 'undefined') {
  Object.assign(window, { NarrationStageLib });
}
