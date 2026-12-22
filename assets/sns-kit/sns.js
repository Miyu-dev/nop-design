// SNS 画像セット用の小さな道具。どれも配置するだけの関数で、フレームワークに依存しない。
window.SNS = {
  // 各 .sns-page にページ番号を書く（data-pageno="off" のページは飛ばす）。total は省略可。
  number(total){
    const ps=[...document.querySelectorAll('.sns-page')];
    ps.forEach((p,k)=>{ if(p.dataset.pageno==='off') return;
      p.insertAdjacentHTML('beforeend',`<div class="pageno">${String(k+1).padStart(2,'0')} / ${total||ps.length}</div>`); });
  },
  // 絵巻（.sns-strip）の継ぎ目をまたぐ要素を置く。seam は何本目の継ぎ目か（1 = 1 枚目と 2 枚目の間）、keep は左の画像に残す割合（0.66 = 左に 2/3）
  straddle(el, seam, keep, W=1080){ const w=el.offsetWidth; el.style.left=(seam*W - keep*w)+'px'; },
  // 画像をまたいで続く線。既定値は 1080×1350 向け。y(x) は連続した垂れ下がりの曲線で、周期を 2 枚分にして最も低い点が継ぎ目に来ないようにする
  wire(strip, {base=1080, sag=90, period=2160, phase=300, color='#211F1C', width=5}={}){
    const W=strip.offsetWidth, y=x=>base+sag*(1-Math.cos(2*Math.PI*(x+phase)/period))/2;
    let d=''; for(let x=-10;x<=W+10;x+=10) d+=(x<0?'M':'L')+x+' '+y(x).toFixed(1);
    strip.insertAdjacentHTML('afterbegin',`<svg class="abs" style="left:0;top:0" width="${W}" height="${strip.offsetHeight}"><path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linecap="round"/></svg>`);
    return y;
  },
  // 切り抜き画像を wire() の線の上に「立たせる」。foot=[fx,fy] は接地点の画像内での比率、cx は接地点の x 座標、natural は画像の元サイズ [w,h]
  perch(strip, y, src, cx, h, foot, natural){
    const [w0,h0]=natural, w=w0*h/h0, im=new Image(); im.src=src; im.className='cutout';
    Object.assign(im.style,{left:(cx-foot[0]*w)+'px', top:(y(cx)-foot[1]*h+6)+'px', height:h+'px'}); strip.appendChild(im); return im;
  }
};
