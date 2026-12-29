"""/comunidadv2 · versión ampliada de 26 placas («Rendición de cuentas 2026 · Comunidad», artifact de Redes del 2026-12-23)
rehecha como HTML real, con la estética de v2 (violeta / esmeralda / turquesa, DM Sans, «›››») y animaciones de entrada.
Reusa el CSS de la versión anterior (respaldo-16-placas.html) y le suma los componentes nuevos.
Uso: python3 -I herramientas/comunidadv2/armar26.py → scroll/comunidadv2.html
(armar.py armaba la versión de 16 placas; ya no se usa)."""
import pathlib, re
AQUI = pathlib.Path(__file__).resolve().parent
SCROLL = AQUI.parent.parent / 'scroll'
vieja = (AQUI / 'respaldo-16-placas.html').read_text(encoding='utf-8')

# ───────────────────────── CSS: el de la versión anterior + lo nuevo
css = re.search(r'<style>\n(.*?)</style>', vieja, re.S).group(1)
css = re.sub(r'\.mz[^{}]*\{[^{}]*\}', '', css)            # el índice se rehace
css = css.replace('.fg img', '.fg :is(img,video)')         # el panel de foto admite video
js_aulas = vieja[vieja.index('// 700 aulas tráiler'):vieja.rindex('\n}\n</script>')]

CSS2 = r'''
/* ===== ampliada: 26 placas ===== */
.fin h2{font-size:clamp(38px,min(4.4vw,11svh),96px)}
#cierre>img{object-position:42% 40%}
ol{margin:0;padding:0}
.os{--bg:var(--viol2);--ink:#fff;--ac:var(--esm);--ly:var(--turq)}
.tu{--bg:var(--turq);--ink:var(--viol2);--ac:var(--viol);--ly:var(--viol)}
.hero.m strong{font-size:clamp(48px,min(6.3vw,13svh),128px)}
.hero.l strong{font-size:clamp(46px,min(5.4vw,11svh),110px)}
.k small{font-size:inherit}
.nt2{margin-top:clamp(12px,2svh,22px);font-size:clamp(13px,.95vw,16px);opacity:.78;max-width:46em}
/* índice */
#ejes h2{padding-bottom:clamp(16px,3svh,34px)}
.mz{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.mz>div{color:#fff;padding:clamp(16px,2vw,34px) clamp(16px,2vw,34px) clamp(52px,4.2vw,72px);display:flex;flex-direction:column;justify-content:space-between;gap:clamp(12px,1.6vw,26px);min-height:130px}
.mz .cb{color:inherit;text-decoration:none;display:flex;flex-direction:column;gap:clamp(10px,1.5vw,24px)}
.mz .cb>b{font-size:clamp(25px,3.1vw,56px);line-height:1.05;letter-spacing:-.025em}
.mz .nn{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(12px,2vw,48px);align-items:end}
.mz .d{display:block;font-size:clamp(13px,1vw,18px);line-height:1.2;max-width:15em}
.mz .d strong{display:block;font-size:clamp(24px,2.8vw,60px);font-weight:800;letter-spacing:-.04em;line-height:1;margin-bottom:6px;white-space:nowrap}
.mz .d.o strong{font-weight:300}
.mz .sub{font-size:clamp(13px,.95vw,17px);font-weight:700;line-height:1.55}
.mz .sub a{color:inherit;text-decoration:none;border-bottom:1.5px solid color-mix(in srgb,currentColor 40%,transparent)}
.mz .sub a:hover{border-bottom-color:currentColor}
.mz .sub i{font-style:normal;font-weight:400;opacity:.85}.mz .sub span{display:block}
.mz .vi{background:var(--viol)}.mz .ve{background:var(--esm);color:var(--noche)}.mz .os{background:var(--viol2)}.mz .tu{background:var(--turq);color:var(--noche)}
.mz .ve .sub,.mz .tu .sub{color:var(--viol2)}
/* barras segmentadas */
.sg{margin-top:clamp(14px,2.6svh,28px);max-width:38vw}
.sgt{display:flex;justify-content:space-between;font-size:clamp(15px,1.2vw,21px);font-weight:700}
.sg .tr{margin:10px 0 8px}
.sg .lg{display:flex;flex-wrap:wrap;gap:4px 20px;font-size:clamp(14px,1.05vw,19px)}
.sg{--t1:var(--esm);--t2:var(--turq);--t3:#c9a8fa}
.blanco .sg{--t1:#00a85a;--t2:#10a39a;--t3:#7a6a99}
.sg .lg .a b{color:var(--t1)}.sg .lg .b b{color:var(--t2)}.sg .lg .c b{color:var(--t3)}
.blanco .sg .tr .c{background:#cfc6e0}
.nota{margin-top:clamp(12px,2svh,22px);font-weight:700;color:var(--ac);font-size:clamp(15px,1.2vw,21px)}
/* seguridad: el video ocupa el panel */
.fg video{background:var(--viol2)}
/* rutas con tres datos */
.full .ln{max-width:34vw}.full .bars{padding-bottom:clamp(60px,6svh,72px)}.mapa .hero strong{font-size:clamp(56px,min(7vw,14svh),140px)}
/* mapa de accesos */
.mapa{grid-template-columns:minmax(0,42fr) minmax(0,58fr)}
.mp{align-self:stretch;display:flex;flex-direction:column;min-width:0;background:#fff}
.mp{overflow:hidden}.mp svg{display:block;width:100%;flex:1;min-height:0;overflow:visible}.mp .lyd{position:relative;z-index:1}
.mp .lyd{background:var(--viol2);color:#fff;padding:clamp(16px,2.4svh,30px) clamp(20px,2.4vw,44px) clamp(18px,3svh,36px);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,1.4vw,28px)}
.lyd h3{font-size:clamp(14px,1.1vw,20px);display:flex;align-items:center;gap:9px;margin-bottom:8px}
.lyd h3 i{width:clamp(14px,1.1vw,20px);aspect-ratio:1;border-radius:50%;border:3px solid #fff;flex:none}
.lyd ol{list-style:none;font-size:clamp(12px,.92vw,17px);line-height:1.25;display:grid;gap:5px}
.lyd li{display:grid;grid-template-columns:1.5em minmax(0,1fr)}.lyd li b{font-weight:800}
.mp .t1{fill:var(--viol)}.mp .pn text{font:800 22px "DM Sans",sans-serif;text-anchor:middle}
.rt{fill:none;stroke-linecap:round;stroke-linejoin:round}
.rt.g{stroke:#b7bfc9;stroke-width:12}.rt.v{stroke:var(--viol);stroke-width:15}.rt.vv{stroke:#fff;stroke-width:4}.rt.y{stroke:#fcbf1e;stroke-width:12}.rt.vd{stroke:#0aa862;stroke-width:12}
.rv2{fill:none;stroke:#c3eeee;stroke-linecap:round}
.tg{font:800 25px "DM Sans",sans-serif;fill:#fff}.tgr{fill:var(--viol2)}.tgg{fill:#0aa862}
.cd{font:800 33px "DM Sans",sans-serif;fill:var(--viol2)}.rl{font:700 21px "DM Sans",sans-serif;fill:#0e8c87}.rl2{font:700 22px "DM Sans",sans-serif;fill:var(--viol)}
/* mapa de Vaca Muerta */
.vm2 .vm-ctx path{fill:none;stroke:#aab4c8;stroke-opacity:.42;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.vm2 .vmh{stroke:#fff;stroke-width:26}.vm2 .vmq{stroke-width:11}
.vm2 .vmq.p{stroke:var(--viol)}.vm2 .vmq.a{stroke:#0aa862}
.vm2 .vm-reg{fill:#7d6aa8;font-size:21px;font-weight:700;letter-spacing:.22em}
.vm2 .vm-pueblo circle{fill:var(--viol2);stroke:#fff;stroke-width:4}
.vm2 .vm-pueblo text{fill:var(--viol2);font:800 31px "DM Sans",sans-serif;paint-order:stroke;stroke:#fff;stroke-width:8px;stroke-linejoin:round}
.vm2 .vm-tag rect{fill:var(--viol2)}.vm2 .vm-tag.a rect{fill:#0aa862}
.vm2 .vm-tag text{fill:#fff;font:800 29px "DM Sans",sans-serif}
.vm2 .vm-tag .ld{stroke:var(--viol2);stroke-width:2.6;fill:none}
.vm2 .vm-tag .pt{fill:#fff;stroke:var(--viol2);stroke-width:4}.vm2 .vm-tag.a .pt{stroke:#0aa862}
.vm2 .vm-esc rect{fill:none;stroke:var(--viol2);stroke-width:2}.vm2 .vm-esc rect.m{fill:var(--viol2)}
.vm2 .vm-esc text{fill:var(--viol2);font:700 20px "DM Sans",sans-serif}.vm2 .vm-esc .nrt{fill:var(--viol2)}
.mp .lyd.km{grid-template-columns:repeat(2,minmax(0,1fr))}
.lyd.km li{grid-template-columns:4.6em minmax(0,1fr)}
.lyd.km h3 i.vp{background:var(--viol);border-color:var(--viol)}.lyd.km h3 i.va{background:#0aa862;border-color:#0aa862}
@media(max-width:820px){.vm2 svg{aspect-ratio:1200/825;width:120%;margin-left:-12%}}
/* barras horizontales */
.vmr{display:flex;flex-direction:column;align-self:stretch;background:var(--viol);min-width:0}
.vmr .hbs{flex:1}.vmr>img{width:100%;flex:0 0 49%;min-height:0;object-fit:cover;object-position:50% 40%}
.hbs{display:grid;gap:clamp(10px,2svh,22px);align-content:center;padding:clamp(18px,3.4svh,40px) clamp(20px,3vw,56px) clamp(22px,4svh,48px)}
.hbs h3{font-size:clamp(17px,1.4vw,25px)}
.hb{display:grid;grid-template-columns:minmax(0,7.4em) minmax(0,1fr);gap:14px;align-items:center;font-size:clamp(14px,1.1vw,20px)}
.hb .tk{display:flex;align-items:center;gap:12px}.hb i{display:block;height:clamp(16px,2.6svh,28px);background:var(--esm);flex:none;width:calc(var(--w)*.78%)}.hb b{font-weight:800;white-space:nowrap}
.tu .hb i,.pr .hb i{background:var(--viol)}
.ps{position:relative}.ps>img.bgp{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.ps::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgb(47 12 102/.93),rgb(47 12 102/.8) 55%,rgb(47 12 102/.55))}
.pr{align-self:stretch;position:relative;z-index:1;background:var(--turq);color:var(--viol2);display:flex;flex-direction:column;justify-content:center;padding:clamp(24px,5svh,60px) clamp(20px,3.6vw,70px)}
/* vuelos */
.vr{align-self:stretch;background:var(--esm);color:var(--viol2);display:flex;flex-direction:column;justify-content:center;padding:clamp(24px,5svh,60px) clamp(20px,3.6vw,70px)}
.vr h3{font-size:clamp(17px,1.4vw,25px);margin-bottom:clamp(6px,1.4svh,16px)}
.it{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 18px;border-top:1.5px solid rgb(47 12 102/.28);padding:clamp(12px,2.2svh,24px) 0;align-items:start}
.it b{font-size:clamp(20px,1.7vw,32px);letter-spacing:-.03em}.it p{grid-column:1;font-size:clamp(15px,1.15vw,21px);line-height:1.3}
.chip{font-style:normal;font-weight:700;font-size:clamp(12px,.9vw,16px);padding:4px 12px;border-radius:99px;background:var(--viol);color:#fff;white-space:nowrap}
.chip.p{background:transparent;color:var(--viol2);box-shadow:inset 0 0 0 2px var(--viol2)}
/* luz y agua */
.lz{grid-template-columns:1fr 1fr;position:relative}
.lz>div{position:relative;padding:clamp(120px,22svh,250px) 4vw clamp(32px,6svh,72px) 6.3vw;display:flex;flex-direction:column;justify-content:center;background:var(--bg);color:var(--ink);overflow:hidden}
.lz>div:last-child{padding-left:4vw;padding-right:6.3vw}
.lz .tu{--bg:var(--turq)}.lz .os{--bg:var(--viol2)}
.px{position:absolute;right:clamp(16px,4vw,80px);top:clamp(16px,4svh,50px);width:clamp(80px,9vw,200px);display:grid;gap:3px;pointer-events:none}
.px i{aspect-ratio:1;background:rgb(255 255 255/.07);display:block}
.os .px i.l{background:var(--esm)}.tu .px i.l{background:var(--viol)}.tu .px i.h{background:#fff}.os .px i{background:rgb(255 255 255/.07)}.tu .px i{background:rgb(47 12 102/.1)}.tu .px i.l,.tu .px i.h{background:var(--viol)}.tu .px i.h{background:#fff}
.lz .hero{margin-top:clamp(14px,3svh,32px)}
/* turismo */
.vs.ph figure{display:flex;flex-direction:column;background:var(--viol2)}
.vs.ph figure::after{display:none}
.vs.ph img{position:static;width:100%;height:40%;object-fit:cover;flex:none;display:block}
.vs.ph figcaption{position:static;padding:clamp(14px,2.2svh,26px) calc(var(--p) + .6vw) 0 calc(var(--p) + 1vw);flex:1;display:flex;flex-direction:column}
.vs.ph figure:first-child figcaption{padding-left:6.3vw}
.vs.ph strong{font-size:clamp(40px,min(3.5vw,8svh),80px);letter-spacing:-.05em}
.vs.ph span{font-size:clamp(18px,1.5vw,28px);min-height:0;margin-top:8px}
.vs.ph p{min-height:0;border-top:1.5px solid rgb(255 255 255/.3)}
.vs.ph .mt{margin-top:0}
.vs.ph figure.gv{background:var(--esm);color:var(--viol2);justify-content:flex-end}
.vs.ph figure.gv figcaption{flex:none;justify-content:flex-end;padding-bottom:clamp(20px,3.6svh,40px)}
.vs.ph figure.gv strong{color:var(--viol)}.vs.ph figure.gv p{border-top-color:rgb(47 12 102/.3)}.vs.ph figure.gv p b{color:var(--viol)}
.vs .mt{display:block;font-style:normal;font-weight:800;font-size:clamp(20px,1.8vw,34px);letter-spacing:-.03em;margin-top:12px}
.vs p b{color:var(--esm)}
/* operadoras */
.opr{align-self:stretch;background:var(--turq);color:var(--viol2);display:flex;flex-direction:column;justify-content:center;padding:clamp(24px,5svh,60px) clamp(20px,3.6vw,70px);list-style:none}
.opr li{display:grid;grid-template-columns:2.2em minmax(0,1fr);gap:4px 12px;border-top:1.5px solid rgb(47 12 102/.28);padding:clamp(12px,2.4svh,26px) 0;align-items:center}
.opr li:first-child{border-top:0}
.opr em{font-style:normal;font-weight:800;font-size:clamp(30px,3vw,56px);color:var(--viol);grid-row:span 2;letter-spacing:-.04em;line-height:1}
.opr b{font-size:clamp(20px,1.7vw,32px);letter-spacing:-.03em}.opr span{font-size:clamp(15px,1.2vw,22px)}
/* deuda / punto de partida */
.cols div{position:relative}
.cols.n4{grid-template-columns:repeat(4,minmax(0,1fr))}.cols .gy i{background:#c9c0db}
/* barril */
.bq{align-self:center;padding:0 5vw 0 1vw}.bq svg{display:block;width:100%;max-height:84svh}
.bq text{font-family:"DM Sans",sans-serif}
.bq .pc{font-weight:800;font-size:44px;text-anchor:middle;letter-spacing:-.03em}
.bq .lb{font-size:23px;fill:#fff;font-weight:400}.bq .lb.g{font-weight:800;fill:var(--esm)}
/* gnl */
.gn{position:relative;--bg:var(--viol)}.gn>img.bgp{position:absolute;left:0;top:0;width:60%;height:100%;object-fit:cover;opacity:.32;mix-blend-mode:luminosity}
.gn::after{content:"";position:absolute;inset:0 40% 0 0;background:linear-gradient(90deg,rgb(90 31 176/.55),var(--viol) 100%);z-index:0}
.tl{align-self:stretch;position:relative;z-index:1;background:var(--viol2);color:#fff;padding:clamp(24px,5svh,60px) clamp(20px,3.4vw,66px);display:flex;flex-direction:column;justify-content:center}
.tl h3{font-size:clamp(17px,1.4vw,25px);margin-bottom:clamp(10px,2.6svh,30px)}
.tl ol{list-style:none;position:relative;display:grid;gap:clamp(18px,4svh,46px);padding-left:clamp(88px,8vw,150px)}
.tl ol::before{content:"";position:absolute;left:calc(clamp(88px,8vw,150px) - 22px);top:10px;bottom:10px;width:3px;background:rgb(255 255 255/.3);transform-origin:top}
.tl li{position:relative}.tl li::before{content:"";position:absolute;left:-30px;top:.55em;width:16px;height:16px;border-radius:50%;background:var(--viol2);box-shadow:0 0 0 3px var(--turq)}
.tl .yr{position:absolute;left:calc(-1*clamp(88px,8vw,150px));top:.35em;width:calc(clamp(88px,8vw,150px) - 46px);text-align:right;font-weight:700;font-size:clamp(14px,1.3vw,24px)}
.tl em{display:block;font-style:normal;font-size:clamp(11px,.85vw,15px);font-weight:700;color:var(--esm);text-transform:uppercase;letter-spacing:.06em}
.tl b{font-size:clamp(22px,2vw,38px);letter-spacing:-.03em;display:block}.tl p{font-size:clamp(15px,1.25vw,23px);line-height:1.3;opacity:.9;margin-top:4px}
.tl .nt3{margin-top:clamp(12px,3svh,34px);font-size:clamp(12px,.9vw,16px);opacity:.75}
/* desafío */
.dz{--bg:var(--viol2)}.dz .tx{border-left:6px solid var(--esm);margin:0;align-self:stretch;display:flex;flex-direction:column;justify-content:center;padding-top:clamp(20px,4svh,50px);padding-bottom:clamp(40px,6svh,70px);padding-left:calc(6.3vw - 6px)}
.dz .ln li{padding:clamp(6px,1svh,12px) 0}.dz .hero{margin-top:clamp(10px,2svh,22px)}.dz .gente{align-self:center;padding:0 6.3vw 0 3vw}
.dz .gente h3{font-size:clamp(17px,1.4vw,25px);margin-bottom:clamp(10px,2svh,22px)}
.pp{display:grid;grid-template-columns:repeat(21,minmax(0,1fr));gap:clamp(2px,.28vw,5px)}.pp i{aspect-ratio:1;background:#8a55dc;display:block}.pp i.e{background:var(--esm)}
.dz .lgn{display:flex;gap:24px;flex-wrap:wrap;margin-top:14px;font-size:clamp(13px,1vw,18px)}.lgn span::before{content:"";display:inline-block;width:.9em;height:.9em;background:#8a55dc;margin-right:8px;vertical-align:-1px}.lgn .e::before{background:var(--esm)}

@property --x{syntax:"<percentage>";inherits:false;initial-value:0%}
@property --y{syntax:"<percentage>";inherits:false;initial-value:0%}
/* ===== animaciones de entrada (solo con JS y sin «reducir movimiento») ===== */
.js .rv:not(.in){opacity:0;transform:translateY(26px)}
.js .rv.in{transition:opacity .85s cubic-bezier(.2,.7,.2,1) calc(var(--d,0)*1ms),transform .85s cubic-bezier(.2,.7,.2,1) calc(var(--d,0)*1ms)}
.js .ch path{stroke-dasharray:16;stroke-dashoffset:16}
.js .in .ch path{stroke-dashoffset:0;transition:stroke-dashoffset .55s ease calc(var(--d,0)*1ms + 150ms)}
.js .in .ch path:nth-child(2){transition-delay:calc(var(--d,0)*1ms + 280ms)}.js .in .ch path:nth-child(3){transition-delay:calc(var(--d,0)*1ms + 410ms)}
/* fotos con cuña: dos vectores de color la cubren y se retiran hacia el texto; <u> los recorta a la forma de la foto + su línea, así nunca pasan sobre el fondo */
.js .fg u{position:absolute;top:0;right:0;height:100%;width:calc(100% + 7.4vw + 2px);z-index:3;pointer-events:none;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,calc(18% - .432vw) 50%)}
.js .fg u::before,.js .fg u::after{content:"";position:absolute;inset:0;clip-path:polygon(0 0,calc(var(--x) - 18% + .432vw) 0,var(--x) 50%,calc(var(--x) - 18% + .432vw) 100%,0 100%);--x:-4%}
.js .fg u::before{background:var(--ly);clip-path:polygon(calc(var(--x) - 18% + .432vw) 0,var(--x) 50%,calc(var(--x) - 18% + .432vw) 100%,calc(var(--x) - 23% + .432vw) 100%,calc(var(--x) - 5%) 50%,calc(var(--x) - 23% + .432vw) 0)}.js .fg u::after{background:var(--viol)}
.js .fg.aw:not(.in) u::before{--x:126%}.js .fg.aw:not(.in) u::after{--x:122%}
.js .fg.aw.in u::before,.js .fg.aw.in u::after{transition:--x 1.9s cubic-bezier(.62,0,.18,1) calc(var(--d,0)*1ms)}
.js .flip .fg u{right:auto;left:0;width:calc(100% + 2.4vw + 2px);clip-path:polygon(0 0,calc(84% + .384vw) 0,100% 50%,calc(84% + .384vw) 100%,0 100%)}
.js .flip .fg u::before,.js .flip .fg u::after{clip-path:polygon(100% 0,calc(var(--x) - 16% + .384vw) 0,var(--x) 50%,calc(var(--x) - 16% + .384vw) 100%,100% 100%);--x:104%}
.js .flip .fg u::before{clip-path:polygon(calc(var(--x) - 16% + .384vw) 0,var(--x) 50%,calc(var(--x) - 16% + .384vw) 100%,calc(var(--x) - 11% + .384vw) 100%,calc(var(--x) + 5%) 50%,calc(var(--x) - 11% + .384vw) 0)}
.js .flip .fg.aw:not(.in) u::before{--x:-10%}.js .flip .fg.aw:not(.in) u::after{--x:-7%}
/* barras: se dibujan */
.js .aw:not(.in) .tr,.js .tr.aw:not(.in){clip-path:inset(0 100% 0 0)}
.js .tr.aw.in{clip-path:inset(0);transition:clip-path 1.1s cubic-bezier(.6,0,.2,1) calc(var(--d,0)*1ms + 250ms)}
.js .cols.aw:not(.in) i{clip-path:inset(100% 0 0 0)}.js .cols.aw:not(.in) b,.js .cols.aw:not(.in) span{opacity:0}
.js .cols.aw.in i{clip-path:inset(0);transition:clip-path .9s cubic-bezier(.6,0,.2,1) calc(var(--d,0)*1ms + 250ms + var(--i,0)*110ms)}
.js .cols.aw.in b,.js .cols.aw.in span{transition:opacity .6s ease calc(var(--d,0)*1ms + 650ms + var(--i,0)*110ms)}
.js .hbs.aw:not(.in) .hb i{clip-path:inset(0 100% 0 0)}.js .hbs.aw:not(.in) .hb b,.js .hbs.aw:not(.in) .hb span{opacity:0}
.js .hbs.aw.in .hb i{clip-path:inset(0);transition:clip-path .9s cubic-bezier(.6,0,.2,1) calc(var(--d,0)*1ms + 200ms + var(--i,0)*110ms)}
.js .hbs.aw.in .hb b,.js .hbs.aw.in .hb span{transition:opacity .6s ease calc(var(--d,0)*1ms + 500ms + var(--i,0)*110ms)}
/* portada y cierre: los vectores de color cubren todo y se retiran hacia el texto; la foto queda debajo (solo un zoom leve, sin fundido) */
.js .cv>.t,.js .cv>.v{width:100%;--x:59%;--y:44%;clip-path:polygon(0 0,calc(var(--x) - 14.2%) 0,var(--x) 50%,calc(var(--x) - 14.2%) 100%,0 100%)}
.js .cv>.v{--x:56%;--y:47%;clip-path:polygon(0 0,calc(var(--x) - 13.4%) 0,var(--x) 50%,calc(var(--x) - 13.4%) 100%,0 100%)}
.js .cv>.t.aw:not(.in){--x:126%;--y:-14%}.js .cv>.v.aw:not(.in){--x:122%;--y:-16%}
.js .cv>.v.aw.in{transition:--x 2s cubic-bezier(.62,0,.18,1) 0s,--y 2s cubic-bezier(.62,0,.18,1) 0s}
.js .cv>.t.aw.in{transition:--x 2s cubic-bezier(.62,0,.18,1) 0s,--y 2s cubic-bezier(.62,0,.18,1) 0s}
.js .cv>img.rv:not(.in){opacity:1;transform:scale(1.08)}
.js .cv>img.rv.in{transition:transform 3.2s cubic-bezier(.16,.8,.2,1)}
/* índice */
.js .mz>div.rv:not(.in){transform:translateY(34px) scale(.97)}
/* mapa */
.js .mp .aw:not(.in) .rt{stroke-dasharray:1;stroke-dashoffset:1}
.js .mp .aw.in .rt{stroke-dasharray:1;stroke-dashoffset:0;transition:stroke-dashoffset 1.2s cubic-bezier(.5,0,.2,1) calc(var(--d,0)*1ms + var(--i,0)*120ms)}
.js .mp .aw:not(.in) .pn{opacity:0;transform:scale(.3)}.js .mp .aw:not(.in) .lbl{opacity:0}
.js .mp .aw.in .pn{transition:opacity .4s ease calc(var(--d,0)*1ms + 700ms + var(--i,0)*110ms),transform .5s cubic-bezier(.3,1.7,.5,1) calc(var(--d,0)*1ms + 700ms + var(--i,0)*110ms)}
.js .mp .aw.in .lbl{transition:opacity .8s ease calc(var(--d,0)*1ms + 300ms)}
.mp .pn{transform-box:fill-box;transform-origin:center}
.mp .aw.in .pn circle{animation:pulso 3.2s ease-out calc(2.2s + var(--i,0)*.25s) infinite}
@keyframes pulso{0%{filter:drop-shadow(0 0 0 rgb(90 31 176/.55))}12%{filter:drop-shadow(0 0 12px rgb(90 31 176/.0))}100%{filter:none}}
/* barril */
.js .bq.aw:not(.in) .sgm{opacity:0;transform:translateY(-70px)}.js .bq.aw:not(.in) .lbs{opacity:0;transform:translateX(-14px)}
.js .bq.aw.in .sgm{transition:opacity .5s ease calc(var(--d,0)*1ms + var(--i,0)*230ms),transform .9s cubic-bezier(.3,1.4,.5,1) calc(var(--d,0)*1ms + var(--i,0)*230ms)}
.js .bq.aw.in .lbs{transition:opacity .6s ease calc(var(--d,0)*1ms + 1300ms + var(--i,0)*120ms),transform .6s ease calc(var(--d,0)*1ms + 1300ms + var(--i,0)*120ms)}
.bq .sgm.neu{animation:resp 3.4s ease-in-out 3.4s infinite}
@keyframes resp{0%,100%{filter:none}50%{filter:brightness(1.12) drop-shadow(0 0 14px rgb(0 245 122/.55))}}
/* línea de tiempo del GNL */
.js .tl.aw:not(.in) ol::before{transform:scaleY(0)}.js .tl.aw:not(.in) li{opacity:0;transform:translateX(26px)}
.js .tl.aw.in ol::before{transition:transform 1.6s cubic-bezier(.5,0,.2,1) calc(var(--d,0)*1ms + 200ms)}
.js .tl.aw.in li{transition:opacity .8s ease calc(var(--d,0)*1ms + 500ms + var(--i,0)*420ms),transform .8s cubic-bezier(.2,.7,.2,1) calc(var(--d,0)*1ms + 500ms + var(--i,0)*420ms)}
/* íconos de píxeles y cuadrito de personas */
.js .px.aw:not(.in) i.l,.js .px.aw:not(.in) i.h{opacity:0;transform:scale(.2)}
.js .px.aw.in i.l,.js .px.aw.in i.h{transition:opacity .35s ease calc(var(--d,0)*1ms + var(--i,0)*28ms + 300ms),transform .45s cubic-bezier(.3,1.6,.5,1) calc(var(--d,0)*1ms + var(--i,0)*28ms + 300ms)}
.js .pp.aw:not(.in) i{opacity:0;transform:scale(.2)}
.js .pp.aw.in i{transition:opacity .3s ease calc(var(--d,0)*1ms + var(--i,0)*9ms + 200ms),transform .4s cubic-bezier(.3,1.6,.5,1) calc(var(--d,0)*1ms + var(--i,0)*9ms + 200ms)}
@media(max-width:820px){
#cierre>img{object-position:77% 40%}
.js .fg u,.js .flip .fg u{left:0;right:0;width:100%;height:calc(100% + 16px);clip-path:polygon(0 0,100% 0,100% calc(88% + 1.7px),50% 100%,0 calc(88% + 1.7px))}
.js .fg u::before,.js .fg u::after,.js .flip .fg u::before,.js .flip .fg u::after{clip-path:polygon(0 calc(var(--y) - 12% + 1.7px),50% var(--y),100% calc(var(--y) - 12% + 1.7px),100% 100%,0 100%);--y:106%}
.js .fg u::before,.js .flip .fg u::before{clip-path:polygon(0 calc(var(--y) - 12% + 1.7px),50% var(--y),100% calc(var(--y) - 12% + 1.7px),100% calc(var(--y) - 7% + 1.7px),50% calc(var(--y) + 5%),0 calc(var(--y) - 7% + 1.7px))}
.js .fg.aw:not(.in) u::before,.js .flip .fg.aw:not(.in) u::before{--y:-2%}.js .fg.aw:not(.in) u::after,.js .flip .fg.aw:not(.in) u::after{--y:1%}
.js .fg.aw.in u::before,.js .fg.aw.in u::after,.js .flip .fg.aw.in u::before,.js .flip .fg.aw.in u::after{transition:--y 1.9s cubic-bezier(.62,0,.18,1) calc(var(--d,0)*1ms)}
.js .cv>.t,.js .cv>.v{inset:0;height:100%;clip-path:polygon(0 calc(var(--y) + 6.7%),50% var(--y),100% calc(var(--y) + 6.7%),100% 100%,0 100%)}
.js .cv>.v{clip-path:polygon(0 calc(var(--y) + 6.4%),50% var(--y),100% calc(var(--y) + 6.4%),100% 100%,0 100%)}
.mz{grid-template-columns:minmax(0,1fr)}.mz .d{max-width:none}.mz .nn{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.mz .d strong{font-size:clamp(24px,8vw,40px)}
.sg{max-width:none}.full .ln{max-width:none}
.mapa,.lz{grid-template-columns:minmax(0,1fr)}.mp .lyd{grid-template-columns:repeat(2,minmax(0,1fr))}.mp svg{flex:none;aspect-ratio:1260/770;height:auto}
.vmr>img{flex:none;height:56vw;max-height:340px}.hbs{padding:26px 24px 34px}.pr,.vr,.opr,.tl{padding:34px 24px 40px}
.lz>div,.lz>div:last-child{padding:40px 24px 48px}.px{width:84px;top:auto;bottom:18px;right:20px;opacity:.55}
.vs.ph figure,.vs.ph figure:first-child,.vs.ph figure:last-child{height:auto;min-height:0;clip-path:none}.vs.ph img{height:52vw;max-height:300px}.vs.ph figcaption,.vs.ph figure:first-child figcaption{padding:20px 24px 26px}
.vs.ph strong{font-size:clamp(46px,15vw,80px)}.vs.ph figure.gv{justify-content:flex-start}.vs.ph figure.gv figcaption{padding-top:30px;flex:none}
.vs .mt{font-size:22px}
.bq{padding:0 24px 48px}.bq svg{max-height:none}.gn>img.bgp{width:100%}.gn::after{inset:0}.gn>img.bgp{height:50%}
.dz .tx{margin:36px 24px 0;padding:0 0 0 18px;border-left-width:5px;display:block}.dz .gente{padding:30px 24px 48px}
.cols.n4{height:260px}
}

/* ===== mapas en vectores (2026-12-30): proyectos, corredores bioceánicos y plan vial 2026 ===== */
.mp .lyd.l3{grid-template-columns:repeat(3,minmax(0,1fr))}
.mp .lyd.pv{grid-template-columns:repeat(4,minmax(0,1fr))}
.lyd.d li,.lyd.pv li:has(>span:only-child){display:block}
.lyd.d li b{font-weight:800}
.lyd.pv li{grid-template-columns:4.6em minmax(0,1fr)}
.lyd h3 svg.fl{width:clamp(26px,2.2vw,40px);height:auto;fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;flex:none}
.pv2 .pr-tierra,.co2 .co-tierra{fill:#efe9fb;stroke:none}
.pv2 .pr-lim,.co2 .co-lim{fill:none;stroke:#b8a6e8;stroke-width:3.4;stroke-linejoin:round}
.pv2 .pv-l path{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-width:8}
.pv2 .pv-c{stroke:#25d0c6;stroke-width:19;stroke-opacity:.7}
.pv2 .pv-y{stroke:#fcbf1e;stroke-width:11}
.pv2 .pv-t{stroke:#5a1fb0}.pv2 .pv-g{stroke:#0aa862}.pv2 .pv-r{stroke:#9d92c2}
.pv2 .pv-l path.dis{stroke-dasharray:11 11;stroke-linecap:butt;stroke-width:7}
.pv2 .pv-fl,.co2 .co-fl{fill:none;stroke:#2f0c66;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.pv2 .pv-txt text,.co2 .co-txt text{fill:#2f0c66;font:800 24px "DM Sans",sans-serif;letter-spacing:.01em;paint-order:stroke;stroke:#fff;stroke-width:6px;stroke-linejoin:round}
.pv2 .pv-txt.s text,.co2 .co-txt.s text{font-size:21px;font-weight:700;letter-spacing:0}
.co2 .co-txt text{font-size:29px}.co2 .co-txt.s text{font-size:26px}
.pv2 .pv-lab .ld{fill:none;stroke-width:2.6}.pv2 .pv-lab circle{fill:none;stroke-width:3.5}.pv2 .pv-lab circle.in{stroke:none}
.pv2 .pv-lab.lc .ld,.pv2 .pv-lab.lc circle{stroke:#10a39a}.pv2 .pv-lab.lc circle.in{fill:#10a39a}
.pv2 .pv-lab.ly .ld,.pv2 .pv-lab.ly circle{stroke:#d9a000}.pv2 .pv-lab.ly circle.in{fill:#d9a000}
.pv2 .pv-lab.lr .ld,.pv2 .pv-lab.lr circle{stroke:#5a1fb0}.pv2 .pv-lab.lr circle.in{fill:#5a1fb0}
.pv2 .pv-pto path,.co2 .co-pto path{fill:#2f0c66}.pv2 .pv-pto path.l,.co2 .co-pto path.l{fill:none;stroke:#2f0c66;stroke-width:3}
.co2 .co-l path{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-width:14}
.co2 .co-t{stroke:#25d0c6}.co2 .co-g{stroke:#0aa862}.co2 .co-r{stroke:#5a1fb0}.co2 .co-y{stroke:#fcbf1e}
.pj2 .pr-tierra{fill:#f3effb;stroke:none}.pj2 .pr-mar{fill:#c3eeee;stroke:none}
.pj2 .pr-lim{fill:none;stroke:#b8a6e8;stroke-width:3;stroke-linejoin:round}
.pj2 .pr-rios path{fill:none;stroke:#7fd6d1;stroke-width:6;stroke-opacity:.55;stroke-linecap:round;stroke-linejoin:round}
.pj2 .pr-reg{fill:#7d6aa8;font-size:38px;font-weight:800;letter-spacing:.14em}.pj2 .pr-reg.m{font-size:25px;letter-spacing:.08em;fill:#3b9e9a}
.pj2 .vm-ruta path{fill:none;stroke-linecap:round;stroke-linejoin:round}
.pj2 .vm-ruta .halo{stroke-width:22;stroke-opacity:.2}.pj2 .vm-ruta .lin{stroke-width:9}
.pj2 .vm-ruta.pr-r path{stroke:#5a1fb0}.pj2 .vm-ruta.pr-c path{stroke:#25d0c6}.pj2 .vm-ruta.pr-p path{stroke:#0aa862}.pj2 .vm-ruta.pr-w path{stroke:#2f0c66}
.pj2 .pr-ramal{fill:none;stroke:#2f0c66;stroke-width:9;stroke-linecap:round}
.pj2 .pr-dot{stroke:#fff;stroke-width:4}.pj2 .pr-dot.r{fill:#5a1fb0}.pj2 .pr-dot.c{fill:#25d0c6}.pj2 .pr-dot.p{fill:#0aa862}.pj2 .pr-dot.w{fill:#2f0c66}
.pj2 .vm-tag rect{fill:#5a1fb0}.pj2 .vm-tag.pr-c rect{fill:#25d0c6}.pj2 .vm-tag.pr-p rect{fill:#0aa862}.pj2 .vm-tag.pr-w rect{fill:#2f0c66}
.pj2 .vm-tag text{fill:#fff;font:800 27px "DM Sans",sans-serif}.pj2 .vm-tag.pr-c text{fill:#2f0c66}
.pj2 .vm-pueblo text{fill:#2f0c66;font:800 30px "DM Sans",sans-serif;paint-order:stroke;stroke:#fff;stroke-width:8px;stroke-linejoin:round}
.js .mp .pv2 .pv-l path{opacity:0}.js .mp .pv2 .pv-draw{stroke-dasharray:1;stroke-dashoffset:1;opacity:1}
.js .mp .pv2.in .pv-l path{opacity:1;transition:opacity .6s ease calc(300ms + var(--d,0)*1ms)}
.js .mp .pv2.in .pv-draw{stroke-dashoffset:0;transition:stroke-dashoffset 1.8s cubic-bezier(.5,0,.2,1) .2s}
.js .mp .pv2:not(.in) :is(.pv-fl,.pv-txt,.pv-lab,.pv-pto),.js .mp .co2:not(.in) :is(.co-fl,.co-txt,.co-pto){opacity:0}
.js .mp .pv2.in :is(.pv-fl,.pv-txt,.pv-lab,.pv-pto),.js .mp .co2.in :is(.co-fl,.co-txt,.co-pto){opacity:1;transition:opacity .8s ease 1.1s}
.js .mp .co2 .co-l path{stroke-dasharray:1;stroke-dashoffset:1}
.js .mp .co2.in .co-l path{stroke-dashoffset:0;transition:stroke-dashoffset 1.7s cubic-bezier(.5,0,.2,1) calc(.3s + var(--i,0)*.22s)}
.js .mp .pj2 .vm-ruta path{stroke-dasharray:1;stroke-dashoffset:1}
.js .mp .pj2.in .vm-ruta path{stroke-dashoffset:0;transition:stroke-dashoffset 1.5s cubic-bezier(.5,0,.2,1) calc(.3s + var(--i,0)*.16s)}
.js .mp .pj2:not(.in) :is(.vm-tag,.vm-pueblo,.pr-dot){opacity:0}
.js .mp .pj2.in .vm-tag{opacity:1;transition:opacity .7s ease calc(1.1s + var(--i,0)*.16s)}
.js .mp .pj2.in :is(.vm-pueblo,.pr-dot){opacity:1;transition:opacity .7s ease .9s}
@media(min-width:821px){.mp svg:is(.pv2,.co2,.pj2){flex:1 1 0;height:0;min-height:0}.mp .lyd:is(.pv,.d){padding-right:clamp(90px,8vw,150px)}}
@media(max-width:820px){.mp svg.pv2{aspect-ratio:1156/925}.mp svg.co2{aspect-ratio:1090/1020}.mp svg.pj2{aspect-ratio:1400/1150}.mp .lyd.l3,.mp .lyd.pv{grid-template-columns:repeat(2,minmax(0,1fr))}.pv2 .pv-txt text{font-size:31px;stroke-width:7px}.pv2 .pv-txt.k text{font-size:24.5px}.pv2 .pv-txt.s text{font-size:24px}.co2 .co-txt text{font-size:36px;stroke-width:7px}.co2 .co-txt.s text{font-size:32px}.pj2 .vm-tag text{font-size:30px}.pj2 .vm-pueblo text{font-size:38px}.pj2 .pr-reg{font-size:44px}}
'''

# ───────────────────────── HTML
CH = '<svg class="ch" viewBox="0 0 46 14" aria-hidden="true"><path d="M3 2l5 5-5 5"/><path d="M18 2l5 5-5 5"/><path d="M33 2l5 5-5 5"/></svg>'
def K(a, b=''): return f'<p class="k">{CH}{a}' + (f' <span>{b}</span>' if b else '') + '</p>'
def H2(a, b=''): return f'<h2>{a}' + (f'<br><b>{b}</b>' if b else '') + '</h2>'
def HERO(n, t, c='', cnt=True): return f'<p class="hero {c}"><strong{" data-n" if cnt else ""}>{n}</strong><span>{t}</span></p>'
def LN(rows): return '<ul class="ln">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in rows) + '</ul>'
def TX(*p): return '<div class="tx">' + ''.join(p) + '</div>'
def FG(src, alt, pos, small=''): return f'<div class="fg"><i></i><img src="{src}" alt="{alt}" style="object-position:{pos}" loading="lazy"><u></u>{small}</div>'
def SEG(titulo, total, partes):   # partes = [(valor, texto)]
    t = ''.join(f'<i class="{"abc"[i]}" style="flex:{v.replace(".", "")}"></i>' for i, (v, _) in enumerate(partes))
    lg = ''.join(f'<span class="{"abc"[i]}"><b>{v}</b> {x}</span>' for i, (v, x) in enumerate(partes))
    return f'<div class="sg"><p class="sgt"><span>{titulo}</span><span>{total}</span></p><div class="tr">{t}</div><p class="lg">{lg}</p></div>'

S = []   # placas en orden
# 1 · portada
S.append('''<header id="inicio" class="cv">
  <img src="img/comunidadv2/portada-v1.webp" alt="Rolando Figueroa toma las manos de una vecina">
  <i class="t"></i><i class="v"></i>
  <div><h1>Sigamos<br>cambiando<br><b>Neuquén</b></h1><p>Lo que hicimos en toda la provincia.</p></div>
</header>''')
# 2 · índice
def cell(c, titulo, ir, n1, t1, n2, t2, sub):
    return (f'<div class="{c}"><a class="cb" href="#{ir}"><b>{titulo}</b><span class="nn"><span class="d"><strong data-n>{n1}</strong>{t1}</span>'
            f'<span class="d o"><strong data-n>{n2}</strong>{t2}</span></span></a><p class="sub">{sub}</p></div>')
def L(i, t): return f'<a href="#{i}">{t}</a>'
S.append('<nav id="ejes" aria-label="Índice"><h2>Un mismo rumbo <b>para todo Neuquén</b></h2><div class="mz">' + ''.join([
    cell('os', 'Educación', 'becas', '22.019', 'estudiantes becados', '100.000 m²', 'de escuelas nuevas', L('becas', 'Becas') + ' · ' + L('escuelas', 'Escuelas')),
    cell('vi', 'Salud', 'salud', '102.215 m²', 'de salud: hechos, en obra y por hacer', '42.000 m²', 'del Hospital Norpatagónico', L('salud', 'Hospital Norpatagónico y obras')),
    cell('ve', 'Seguridad', 'seguridad', '350', 'móviles incorporados', '+600', 'plazas carcelarias', L('seguridad', 'Móviles, equipamiento y plazas')),
    cell('vi', 'Infraestructura', 'rutas', '+1.200 km', 'de rutas nuevas en el plan', '32.449', 'soluciones habitacionales',
         '<span><i>Rutas:</i> ' + ' · '.join([L('proyectos', 'Proyectos'), L('corredores', 'Corredores'), L('rutas', 'Plan vial'), L('accesos', 'Accesos'), L('vacamuerta', 'Vaca Muerta'), L('pasos', 'Pasos'), L('vuelos', 'Vuelos')]) + '</span>'
         '<span><i>Servicios:</i> ' + L('gas', 'Gas') + ' · ' + L('luz', 'Luz y agua') + '</span>'
         '<span><i>Comunidad:</i> ' + ' · '.join([L('vivienda', 'Vivienda'), L('deporte', 'Deporte'), L('turismo', 'Turismo')]) + '</span>'),
    cell('os', 'Trabajo', 'empleo', '+14.722', 'puestos de trabajo', '−50%', 'de hogares pobres', ' · '.join([L('empleo', 'Empleo'), L('operadoras', 'Con las empresas'), L('pobreza', 'Menos pobreza')])),
    cell('tu', 'Cuentas claras', 'deuda', '52%', 'de la deuda heredada, ya amortizada', '13%', 'de cada barril queda en Neuquén',
         ' · '.join([L('partida', 'Punto de partida'), L('deuda', 'Deuda'), L('ficha', 'Ficha limpia'), L('energia', 'Energía'), L('gnl', 'GNL'), L('desafio', 'El desafío')])),
]) + '</div></nav>')

def cols(items, n=None, cls=''):
    out = ''.join(f'<div class="{c}" style="--i:{i}"><b>{v}</b><i style="height:{h}%"></i><span>{e}</span></div>' for i, (v, h, e, c) in enumerate(items))
    return f'<div class="cols {cls}">{out}</div>'
# 3 · punto de partida
S.append('<section id="partida" class="s blanco">' + TX(
    K('Punto de partida', 'Diciembre de 2023'), H2('Ordenamos', 'para redistribuir'),
    HERO('U$S 1.800 M', 'de deuda pública, flotante y contratos heredados', 'm'),
    LN([('U$S 1.263 M', 'de deuda pública'), ('U$S 350 M', 'en contratos: más de 140 obras renegociadas'), ('U$S 187 M', 'de deuda flotante'),
        ('83% → 22%', 'de los ingresos: lo que pesaba el financiamiento en 2023 y lo que pesa en 2026')])) +
    '<div class="deu"><h3>Obras que le faltaban a Neuquén, en U$S M</h3>' + cols([('4.000', 100, 'dic-23', ''), ('3.000', 75, '2025', ''), ('2.360', 59, '2026', ''), ('800', 20, '2027', 'gy')], cls='n4') +
    '<p>Déficit de infraestructura con la ciudadanía, según cálculo oficial. 2027, proyección.</p></div></section>')
# 4 · becas
S.append('<section id="becas" class="s os flip">' + TX(
    K('Educación', 'Becas'), H2('Estudiar cambia', 'el destino de una familia'),
    HERO('22.019', 'estudiantes con beca Gregorio Álvarez en 2026'),
    LN([('8 de 10', 'becados universitarios son la primera generación de su familia'), ('3.569', 'jóvenes en la universidad y el terciario: 1.155 se sumaron en 2026'),
        ('85%', 'cumple sus objetivos cada año'), ('75%', 'de los becados son mujeres'), ('$ 38.000 M', 'invertidos en becas. En 2026, el Banco Provincia aporta $ 6.000 M')])) +
    FG('img/comunidadv2/educacion-v1.webp', 'Figueroa recorre una escuela con estudiantes', '48% 50%') + '</section>')
# 5 · escuelas
S.append('<section id="escuelas" class="s esmeralda gr">' + TX(
    K('Educación', 'Escuelas'), H2('Del aula tráiler', 'a la escuela de verdad'),
    HERO('100.000 m²', 'de escuelas nuevas: 20 estadios Ruca Che'),
    LN([('+700', 'aulas nuevas y refaccionadas'), ('+70', 'establecimientos construidos, ampliados o refaccionados'), ('65.000 m²', 'de escuelas técnicas'),
        ('+220', 'establecimientos con mantenimiento escolar'), ('$ 16.000 M', 'en el Plan Pehuén: robótica, computadoras y pizarrones')])) +
    '<div class="cuad"><canvas id="aulas" role="img" aria-label="700 cuadrados, uno por cada aula tráiler, que se reordenan hasta formar una escuela"></canvas><p id="aulas-t"><b>Ninguna en 2028:</b> escuelas de verdad</p></div></section>')
# 6 · salud
S.append('<section id="salud" class="s violeta">' + TX(
    K('Salud'), H2('Alta complejidad', 'sin salir de Neuquén'), HERO('102.215 m²', 'de salud: hechos, en obra y por hacer'),
    LN([('42.000 m²', 'del nuevo Hospital Norpatagónico: en 2026 arrancaron los primeros 10.000'), ('100%', 'del hospital, con recursos provinciales. Primera etapa: 30.000 m²')]),
    SEG('Total en salud', '102.215 m²', [('14.215', 'inaugurados'), ('46.000', 'en ejecución'), ('42.000', 'Norpatagónico')]),
    '<p class="nota">Quirófanos · Cardiopatía infantil · Trasplantes · Oncología</p>') +
    FG('img/comunidadv2/salud-v1.webp', 'Render del nuevo hospital', '34% 50%', '<small>Imagen ilustrativa del proyecto</small>') + '</section>')
# 7 · seguridad
S.append('<section id="seguridad" class="s verde">' + TX(
    K('Seguridad'), H2('Un Neuquén más seguro', 'para vivir tranquilos'), HERO('350', 'móviles policiales incorporados en 3 años'),
    LN([('240', 'son blindados'), ('500', 'móviles más, en proceso de compra'), ('12', 'casillas y cápsulas de vigilancia instaladas, y 5 previstas'),
        ('+600', 'plazas carcelarias en 45 obras: más de 50.000 m²'), ('$ 11.410 M', 'en Taser, Byrna y bodycams, en dos entregas: la primera, completa')])) +
    '<div class="fg"><i></i><video src="video/comunidadv2/moviles-v1.mp4" poster="img/comunidadv2/cartel-moviles-v1.webp" muted loop playsinline preload="none" aria-label="Móviles policiales nuevos formados en una explanada"></video></div></section>')
# 8 · mapas en vectores de la cadena de rutas (mismo cambio que en v1, el 2026-12-30): proyectos de energía, corredores bioceánicos y plan vial 2026.
# Reemplazan la placa «Vamos a duplicar la red pavimentada» (rutas-v2.webp), que repetía lo que cuenta el plan vial. Copia previa: armar26-antes-v1-cambios.py
import sys
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(AQUI.parent / 'comunidadv1'))
import corredores, planvial, proyectos
def ld(c, t, its): return f'<div><h3><i style="background:{c}"></i>{t}</h3><ol>' + ''.join(f'<li><b>{n}</b><span>{x}</span></li>' for n, x in its) + '</ol></div>'
def ldd(c, t, its): return f'<div><h3><i style="background:{c}"></i>{t}</h3><ol>' + ''.join(f'<li><span>{x}</span></li>' for x in its) + '</ol></div>'
# 8a · proyectos de energía
_cf, _rios, _rutas, _pts, _tags, _lug, _reg = proyectos.capas()
mapa_py = (f'<svg class="pj2" viewBox="{proyectos.VB}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de los proyectos de energía entre Neuquén y Río Negro: '
           'oleoducto VMOS (Vaca Muerta Oil Gas) de Añelo a Punta Colorada; SESA, etapa 1 con conexión al Gasoducto San Martín y etapa 2 con un ducto dedicado (San Matías Pipeline, Fuerte Argentino); y Argentina LNG, en el Golfo San Matías. Con Duplicar Norte, Tratayen y Puerto Argentino">'
           '<defs><linearGradient id="prd2" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".1" stop-color="#fff"/></linearGradient>'
           '<mask id="prm2" maskUnits="userSpaceOnUse" x="520" y="20" width="1700" height="1150"><rect x="520" y="20" width="1700" height="1150" fill="url(#prd2)"/></mask></defs>'
           f'<g mask="url(#prm2)">{_cf}{_rios}</g>{_reg}{_rutas}{_pts}{_lug}{_tags}</svg>')
leyenda_py = ('<div class="lyd l3 d">' + ldd('#5a1fb0', 'Oleoducto VMOS', ['<b>Vaca Muerta Oil Gas.</b> De Añelo (Neuquén) a Punta Colorada (Río Negro)']) +
              ldd('#25d0c6', 'Gas · SESA', ['<b>Etapa 1:</b> conexión al Gasoducto San Martín', '<b>Etapa 2:</b> ducto dedicado, San Matías Pipeline y Fuerte Argentino']) +
              ldd('#00f57a', 'GNL · Argentina LNG', ['Golfo San Matías']) + '</div>')
S.append('<section id="proyectos" class="s os mapa">' + TX(
    K('Infraestructura · Energía', 'Proyectos'), H2('Proyectos', 'de energía'),
    HERO('3', 'proyectos para llevar la energía de Neuquén hasta la costa de Río Negro')) +
    '<div class="mp">' + mapa_py + leyenda_py + '</div></section>')
# 8b · corredores bioceánicos
_cof, _cor, _cpa, _cpt = corredores.capas()
mapa_co = (f'<svg class="co2" viewBox="{corredores.VB}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de los corredores bioceánicos de Neuquén: Pichachén – RP6, Pino Hachado – RN22, el Camino de la Fe y la conexión Chos Malal – Confluencia por RP7. '
           'Con los pasos a Chile (Minas Ñuble, Pichachén, Pino Hachado, Icalma, Mamuil Malal, Carirriñe, Hua Hum y Cardenal Samoré) y los puertos de Buenos Aires y Rosario, y de Bahía Blanca y San Antonio Oeste">'
           f'{_cof}{_cor}{_cpa}{_cpt}</svg>')
leyenda_co = ('<div class="lyd d">' + ldd('#25d0c6', 'Corredor', ['Pichachén – RP6']) + ldd('#fcbf1e', 'Corredor', ['Pino Hachado – RN22']) +
              ldd('#00f57a', 'Conexión', ['Chos Malal – Confluencia por RP7']) + ldd('#5a1fb0', 'Turismo religioso', ['Camino de la Fe']) + '</div>')
S.append('<section id="corredores" class="s tu mapa">' + TX(
    K('Infraestructura · Rutas', 'Corredores bioceánicos'), H2('Corredores', 'bioceánicos'),
    HERO('8', 'pasos internacionales con Chile'),
    LN([('Chillán', 'Ñuble · 480.000 hab.'), ('Concepción', 'Biobío · 1.600.000 hab.'), ('Temuco', 'Araucanía · 950.000 hab.'),
        ('Valdivia', 'Los Ríos · 390.000 hab.'), ('P. Montt', 'Los Lagos · 820.000 hab.')]),
    '<p class="nt2">Ciudades y regiones de Chile, al otro lado de los pasos.</p>') +
    '<div class="mp">' + mapa_co + leyenda_co + '</div></section>')
# 8c · plan vial Neuquén 2026
_pf, _pr, _pp, _pl, _pt = planvial.capas()
mapa_pv = (f'<svg class="pv2" viewBox="{planvial.VB}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa del plan vial de Neuquén 2026: red provincial de 2.100 km de rutas pavimentadas, '
           'con los corredores bioceánicos Pichachén – RP6 y Pino Hachado – RN22, el Camino de la Fe y los pasos internacionales a Chile">'
           f'{_pf}{_pr}{_pp}{_pl}{_pt}</svg>')
leyenda_pv = ('<div class="lyd pv">' + ld('#5a1fb0', 'Finalizadas', [('90 km', 'pavimentación'), ('141 km', 'repavimentación')]) +
              ld('#00f57a', 'En ejecución', [('576 km', 'pavimentación'), ('250 km', 'repavimentación')]) +
              ld('#b3a9cf', 'A licitar o ejecutar', [('534 km', 'pavimentación'), ('259 km', 'repavimentación')]) +
              '<div><h3><svg class="fl" viewBox="0 0 40 16" aria-hidden="true"><path d="M3 8H37M3 8l8 -7M3 8l8 7M37 8l-8 -7M37 8l-8 7"/></svg>Referencias</h3><ol>'
              '<li><span>Continua: pavimentación</span></li><li><span>Punteada: repavimentación</span></li><li><span>Flecha: paso a Chile</span></li></ol></div></div>')
S.append('<section id="rutas" class="s os mapa">' + TX(
    K('Infraestructura · Rutas', 'Plan vial 2026'), H2('Plan vial', 'Neuquén 2026'), HERO('2.100 km', 'de rutas pavimentadas en la red provincial'),
    LN([('1.200 km', 'de pavimentación'), ('650 km', 'de repavimentación')])) +
    '<div class="mp">' + mapa_pv + leyenda_pv + '</div></section>')
# 9 · Vaca Muerta (mapa de las obras viales; viene de #31 de la principal) — pedido el 2026-12-28; la de accesos pasa a #10
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'comunidadv1'))
import vmuerta
_ctx, _rutas, _tags, _pueblos = vmuerta.capas('v2')
mapa_vm = ('<svg viewBox="740 -40 1200 825" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de las obras viales de Vaca Muerta: '
           'RP 7, 116 km; RP 8, 95 km; RP 6, 78 km; RP 5, 74 km; circunvalación de Añelo, 51 km; RP 51, 40 km; bypass de Añelo, 23 km. En total, 477 km entre Rincón de los Sauces, Añelo y San Patricio del Chañar">'
           '<defs><linearGradient id="vmd" x1="0" x2="1"><stop offset=".1" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff"/></linearGradient>'
           '<mask id="vmm" maskUnits="userSpaceOnUse" x="740" y="-40" width="1200" height="825"><rect x="740" y="-40" width="1200" height="825" fill="url(#vmd)"/></mask></defs>'
           f'<g mask="url(#vmm)">{_ctx}</g>'
           '<text class="vm-reg lbl" x="1545" y="12">MENDOZA</text><text class="vm-reg lbl" x="1795" y="560" text-anchor="end">RÍO NEGRO</text>'
           f'<g class="aw-r">{_rutas}</g>{_pueblos}{_tags}'
           '<g class="vm-esc lbl"><rect x="880" y="742" width="212" height="9" rx="2"/><rect x="880" y="742" width="106" height="9" rx="2" class="m"/>'
           '<text x="880" y="732">0</text><text x="986" y="732" text-anchor="middle">25</text><text x="1092" y="732" text-anchor="end">50 km</text>'
           '<path class="nrt" d="M1130 718l11 34-11-8-11 8z"/><text x="1130" y="777" text-anchor="middle">N</text></g></svg>')
def lkm(c, t, its): return f'<div><h3><i class="{c}"></i>{t}</h3><ol>' + ''.join(f'<li><b>{k}</b><span>{n}</span></li>' for n, k in its) + '</ol></div>'
leyenda_vm = ('<div class="lyd km">' + lkm('vp', 'Rutas provinciales · 403 km', [('RP 7', '116 km'), ('RP 8', '95 km'), ('RP 6', '78 km'), ('RP 5', '74 km'), ('RP 51', '40 km')]) +
              lkm('va', 'Alrededor de Añelo · 74 km', [('Circunvalación', '51 km'), ('Bypass', '23 km')]) + '</div>')
S.append('<section id="mapavm" class="s os mapa vm2">' + TX(
    K('Infraestructura · Rutas', 'Vaca Muerta'), H2('Agilizamos el tránsito', 'de Vaca Muerta'),
    HERO('477 km', 'de obras viales entre Rincón de los Sauces, Añelo y San Patricio del Chañar')) +
    '<div class="mp">' + mapa_vm + leyenda_vm + '</div></section>')
# 9 · accesos (mapa)
def pin(n, x, y, c, ink='#fff'): return f'<g class="pn" style="--i:{n}"><circle cx="{x}" cy="{y}" r="23" fill="{c}" stroke="#fff" stroke-width="5"/><text x="{x}" y="{y + 8}" fill="{ink}">{n}</text></g>'
V, T, G, Y = '#5a1fb0', '#25d0c6', '#00f57a', '#fcbf1e'
def tag(x, y, w, t, c='tgr'): return f'<g class="lbl"><rect x="{x}" y="{y}" width="{w}" height="38" rx="6" class="{c}"/><text x="{x + w / 2}" y="{y + 27}" class="tg" text-anchor="middle">{t}</text></g>'
mapa = f'''<svg viewBox="20 0 1260 770" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de los 12 accesos a la capital: doble calzada, puentes, accesos ordenados y conexiones nuevas">
<path class="rv2" d="M996 -300L1005 0 1075 330 1170 480 1205 590 1285 675 1700 1050" stroke-width="26"/>
<path d="M-1500 760L20 748 300 736 630 690 700 703 920 748 1285 732 2900 740V1300H-1500Z" fill="#c3eeee"/>
<g class="aw-r"><path class="rt g" pathLength="1" style="--i:0" d="M-500 780L-120 680 62 570L195 505 435 450 730 432 880 421"/>
<path class="rt g" pathLength="1" style="--i:1" d="M-600 1000L-200 840 20 745L260 638 1285 632 2900 632"/>
<path class="rt g" pathLength="1" style="--i:2" d="M893 115L960 240 1016 346 1055 444"/>
<path class="rt vd" pathLength="1" style="--i:3" d="M836 -300L850 0 893 115"/>
<path class="rt v" pathLength="1" style="--i:1" d="M636 -300L640 0 661 218 730 432"/><path class="rt vv" pathLength="1" style="--i:1" d="M636 -300L640 0 661 218 730 432"/>
<path class="rt v" pathLength="1" style="--i:2" d="M62 566L77 622 125 692"/><path class="rt vv" pathLength="1" style="--i:2" d="M62 566L77 622 125 692"/>
<path class="rt v" pathLength="1" style="--i:4" d="M880 421L967 459 1055 444 1133 430 1175 452"/><path class="rt vv" pathLength="1" style="--i:4" d="M880 421L967 459 1055 444 1133 430 1175 452"/>
<path class="rt y" pathLength="1" style="--i:5" d="M655 92L747 87 782 132 835 170 893 115"/>
<path class="rt y" pathLength="1" style="--i:6" d="M730 432L645 540 655 560 855 750"/></g>
<text class="cd lbl" x="440" y="58">Centenario</text><text class="cd lbl" x="426" y="592">Plottier</text><text class="cd lbl" x="855" y="610">Neuquén</text>
<text class="rl lbl" x="1100" y="282">Río Neuquén</text><text class="rl2 lbl" x="320" y="750">Río Limay</text>
{tag(543, 268, 92, 'RP 67')}{tag(240, 408, 176, 'Autovía RN 22')}{tag(173, 663, 93, 'RN 22')}{tag(915, 28, 205, 'RP 7 · Finalizada', 'tgg')}
{pin(1, 77, 622, V)}{pin(2, 661, 218, V)}{pin(3, 1133, 430, V)}{pin(4, 730, 433, T, '#2f0c66')}{pin(5, 1016, 346, T, '#2f0c66')}{pin(6, 880, 421, T, '#2f0c66')}{pin(7, 967, 459, T, '#2f0c66')}
{pin(8, 893, 114, G, '#2f0c66')}{pin(9, 960, 241, G, '#2f0c66')}{pin(10, 1054, 444, G, '#2f0c66')}{pin(11, 747, 87, Y, '#2f0c66')}{pin(12, 655, 560, Y, '#2f0c66')}</svg>'''
def lyd(c, t, its): return f'<div><h3><i style="background:{c}"></i>{t}</h3><ol>' + ''.join(f'<li><b>{n}</b><span>{x}</span></li>' for n, x in its) + '</ol></div>'
leyenda = ('<div class="lyd">' + lyd('transparent', 'Doble calzada', [(1, 'RN 22, ex Bajada de Capex'), (2, 'RP 67, RN 22 – RP 51'), (3, 'Autovía RN 22, a Río Negro')]).replace('<i style="background:transparent">', f'<i style="border-color:{V};background:{V}">') +
    lyd(T, 'Puentes', [(4, 'RP 67 y RN 22'), (5, 'Rotonda Fasinpat'), (6, 'Casimiro Gómez'), (7, 'Los Paraísos')]).replace(f'<i style="background:{T}">', f'<i style="background:{T}">') +
    lyd(G, 'Accesos ordenados', [(8, 'Rotonda Estación Puma'), (9, 'B° 11 de Octubre'), (10, 'Cañadón de las Cabras')]) +
    lyd(Y, 'Conexiones nuevas', [(11, 'RP 67 – RP 7'), (12, 'Balsa Las Perlas – Autovía Norte')]) + '</div>')
S.append('<section id="accesos" class="s os mapa">' + TX(
    K('Infraestructura · Rutas', 'Nuevos accesos'), H2('Llegar más rápido', 'y más seguro'), HERO('12', 'obras en marcha para entrar y salir mejor de la capital'),
    LN([('29 km', 'de doble calzada, con asfalto nuevo'), ('4', 'puentes a distinto nivel, para cruzar sin frenar'),
        ('11 km', 'para unir la Autovía Norte con Balsa Las Perlas: 5 puentes y $ 25.000 M'), ('RP 7', 'finalizada entre Centenario y la RP 51')])) +
    '<div class="mp">' + mapa + leyenda + '</div></section>')
# 10 · Vaca Muerta
def hb(items, mx): return ''.join(f'<div class="hb" style="--i:{i}"><span>{n}</span><div class="tk"><i style="--w:{round(v / mx * 100)}"></i><b>{v} km</b></div></div>' for i, (n, v) in enumerate(items))
S.append('<section id="vacamuerta" class="s os">' + TX(
    K('Infraestructura · Rutas', 'Vaca Muerta'), H2('Agilizamos el tránsito', 'de Vaca Muerta'), HERO('477 km', 'de obras viales, para producir y viajar mejor'),
    LN([('403 km', 'en las rutas provinciales 5, 6, 7, 8 y 51'), ('74 km', 'de circunvalación y bypass para Añelo')])) +
    '<div class="vmr"><img src="img/comunidadv2/vaca-muerta-ruta-v1.webp" alt="Un camión transporta una viga junto al cartel de la RP 7, a Añelo y a Chos Malal" loading="lazy">'
    '<div class="hbs"><h3>Kilómetros por obra</h3>' + hb([('RP 7', 116), ('RP 8', 95), ('RP 6', 78), ('RP 5', 74), ('Circunv. Añelo', 51), ('RP 51', 40), ('Bypass Añelo', 23)], 116) + '</div></div></section>')
# 11 · pasos
S.append('<section id="pasos" class="s violeta ps"><img class="bgp" src="img/comunidadv2/pasos-v1.webp" alt="" loading="lazy">' + TX(
    K('Infraestructura · Rutas', 'Pasos y turismo'), H2('Más cerca de Chile', 'y de los lagos'), HERO('3 → 5', 'pasos pavimentados a Chile: vamos por dos más', cnt=False),
    LN([('12 km', 'Mamuil Malal: fin de obra previsto para el verano de 2027'), ('91 km', 'Pichachén, desde Andacollo hasta el límite'), ('40 km', 'Hua Hum: proyecto de pavimentación 2027'),
        ('700 km', 'Camino de la Fe: 20 localidades y más de 40 capillas')]),
    '<p class="nt2">Además: Caviahue – Copahue, en ejecución, y la circunvalación de Villa La Angostura, a finalizar con fondos provinciales.</p>') +
    '<div class="pr tu"><div class="hbs"><h3>Rutas turísticas: kilómetros de asfalto</h3>' + hb([('Villa Traful', 58), ('Villa Meliquina', 19), ('Moquehue', 13), ('Huechulafquen', 9), ('Lago Lolog', 6), ('Cerro Chapelco', 5)], 58) + '</div></div></section>')
# 12 · vuelos
def it(n, t, chip, p=''): return f'<div class="it"><b>{n}</b><em class="chip{" p" if p else ""}">{chip}</em><p>{t}</p></div>'
S.append('<section id="vuelos" class="s violeta">' + TX(
    K('Infraestructura · Conectividad', 'Hub y vuelos'), H2('Avión, tren y colectivo', 'en un solo lugar'), HERO('50.000 m²', 'para el nuevo Hub de Transporte: hoy son 5.000'),
    LN([('$ 180.000 M', 'de inversión prevista'), ('Concurso', 'abierto, junto a los colegios de profesionales')])) +
    '<div class="vr"><h3>La cordillera, en el mapa aéreo</h3>' + it('Chos Malal', '2 vuelos por semana desde Neuquén, lunes y jueves', 'En marcha') +
    it('San Martín de los Andes', 'Ruta aérea desde Neuquén', 'Habilitada') + it('Caviahue', 'Recuperación del aeropuerto: evaluación hecha, proyecto en marcha', 'Proyecto', 1) +
    it('Villa Pehuenia – Moquehue', 'Aeropuerto para llegar por aire a uno de los destinos más elegidos', 'Proyecto', 1) + '</div></section>')
# 13 · gas
S.append('<section id="gas" class="s esmeralda flip">' + TX(
    K('Infraestructura · Servicios', 'Gas'), H2('El gas llega al norte', 'y a la cordillera'), HERO('4.000', 'usuarios en el Norte Neuquino, con 97% de avance'),
    LN([('+91 km', 'de cañerías en el norte provincial'), ('+24.500', 'hogares con refuerzo de gas en la cordillera y Zapala: U$S 90 M'),
        ('+200.000 m³', 'por día en Añelo: primera etapa ejecutada, la segunda lo duplica'), ('+15.000', 'conexiones para Rincón de los Sauces, con obras previstas para 2027: U$S 130 M')])) +
    FG('img/comunidadv2/servicios-v1.webp', 'Una vecina cocina en su casa', '32% 50%') + '</section>')
# 14 · luz y agua
def pix(arte, cls):
    filas = arte.split('/'); w = len(filas[0]); n = 0; celdas = []
    for f in filas:
        for ch in f:
            if ch == '.': celdas.append('<i></i>')
            else: celdas.append(f'<i class="{"l" if ch == "#" else "h"}" style="--i:{n}"></i>'); n += 1
    return f'<div class="px aw {cls}" style="grid-template-columns:repeat({w},1fr)" aria-hidden="true">' + ''.join(celdas) + '</div>'
RAYO = '........####/.......####./......####../.....####.../....####..../...########./..########../.......###../......###.../.....###..../....###...../...###....../..###......./.###......../###.........'
GOTA = '......##....../......##....../.....####...../.....####...../....######..../....######..../...########.../..##########../..##########../.##hh########./.##hh########./.############./..##########../..##########../...########.../....######..../'
S.append('<section id="luz" class="s lz"><div class="os">' + pix(RAYO, '') + K('Infraestructura · Servicios', 'Luz') + H2('Más energía', 'para cada hogar') + HERO('−30%', 'en la tarifa de la luz') +
    LN([('245 km', 'de líneas de alta tensión'), ('U$S 153 M', 'de inversión eléctrica')]) + '</div><div class="tu">' + pix(GOTA, '') + K('Infraestructura · Servicios', 'Agua') +
    H2('Agua segura', 'para más familias') + HERO('$ 200.000 M', 'en potabilización y tratamiento', 'm') + '</div></section>')
# 15 · vivienda
S.append('<section id="vivienda" class="s blanco flip">' + TX(
    K('Infraestructura', 'Vivienda'), H2('La casa propia', 'vuelve a ser posible'), HERO('32.449', 'soluciones habitacionales: viviendas y lotes con servicios'),
    LN([('U$S 450 M', 'de inversión en vivienda'), ('+2%', 'sobre la inflación: créditos no bancarios para construir o ampliar')]),
    SEG('En qué etapa están', '32.449', [('3.296', 'finalizadas'), ('7.387', 'en ejecución'), ('21.766', 'en gestión')])) +
    FG('img/comunidadv2/vivienda-v2.webp', 'Dos mujeres se abrazan mientras caminan con el cartel «Acá nace un hogar»', '24% 50%') + '</section>')
# 16 · deporte y encuentro
def fig(v, n, mt, b, ciudades, texto=''):
    return (f'<figure><video src="video/comunidadv2/{v}-v1.mp4" poster="img/comunidadv2/cartel-{v}-v1.webp" muted loop playsinline preload="none"></video>'
            f'<figcaption><strong>{n[0]}</strong><span>{n[1]}</span><p><em class="mt">{mt}</em><b>{b}</b>{ciudades}</p></figcaption></figure>')
S.append('<section id="deporte" class="s violeta enc"><div class="tx">' + K('Infraestructura', 'Deporte y encuentro') + '<h2>Un lugar para encontrarnos <b>en cada región</b></h2></div><div class="vs">' +
    fig('natatorios', ('7', 'natatorios'), '$ 134.000 M', 'Uno olímpico, en la capital, para 1.000 espectadores', 'Neuquén · Rincón de los Sauces · Andacollo · Zapala · Plaza Huincul · Piedra del Águila · San Martín de los Andes') +
    fig('paseos', ('10', 'paseos costeros'), '$ 131.800 M', '34 km de ríos y lagos para disfrutar', 'Neuquén · Centenario · Plottier · Senillosa · El Chocón · Villa Traful · Las Coloradas · Aluminé · Andacollo · Moquehue') +
    fig('mayores', ('10', 'centros para adultos mayores'), '32 viviendas en cada uno', 'Casa Activa Neuquén, en La Sirena, ya está terminada', 'Neuquén · Plottier · Centenario · Chos Malal · Rincón de los Sauces · Zapala · Plaza Huincul · Picún Leufú · Piedra del Águila · San Martín de los Andes') +
    fig('deportivos', ('25', 'centros deportivos comunitarios'), '$ 138.000 M', '12 en ejecución y 13 a ejecutar', 'Con ellos, 116 gimnasios en la provincia. Entre otros: Plottier · El Chocón · Chañar · Andacollo · Buta Ranquil · Junín de los Andes · Villa La Angostura') +
    '</div><p class="nt">Incluye imágenes ilustrativas de los proyectos</p></section>')
# 17 · turismo y cultura
def fig2(img, alt, n, t, mt, b, p, c=''):
    foto = f'<img src="img/comunidadv2/{img}-v1.webp" alt="{alt}" loading="lazy">' if img else ''
    return f'<figure class="{c}">{foto}<figcaption><strong>{n}</strong><span>{t}</span><p><em class="mt">{mt}</em><b>{b}</b>{p}</p></figcaption></figure>'
S.append('<section id="turismo" class="s violeta enc"><div class="tx">' + K('Infraestructura', 'Turismo y cultura') + '<h2>Neuquén se disfruta <b>los doce meses</b></h2></div><div class="vs ph">' +
    fig2('termas', 'Vista aérea de las Termas de Copahue', '8.000 m²', 'Termas de Copahue', '$ 36.000 M', 'El doble de superficie', 'Circuito termal, fangoterapia, hotel y restaurante') +
    fig2('museo', 'Render del Museo Paleontológico de Villa El Chocón', '4.000 m²', 'Museo Paleontológico', '$ 24.000 M', 'En Villa El Chocón, en 3 niveles', 'Sala inmersiva, piso de vidrio y parque paleontológico') +
    fig2('convenciones', 'Render de un centro de convenciones', '8.000 m²', '3 centros de convenciones', '$ 42.000 M', 'Chos Malal · Villa Pehuenia · San Martín de los Andes', 'Para congresos, eventos y turismo de reuniones todo el año') +
    fig2('', '', '1.309 m²', 'La Usina, centro de artes escénicas', '$ 2.633 M', 'Recuperamos la primera usina eléctrica de la ciudad, Patrimonio Histórico', 'Auditorio, salas de ensayo, talleres, patios y terraza', 'gv') +
    '</div><p class="nt">Proyectos. Museo y convenciones: imágenes ilustrativas. Termas: vista actual</p></section>')
# 18 · empleo
S.append('<section id="empleo" class="s verde">' + TX(
    K('Trabajo', 'Empleo'), H2('El empleo,', 'la mejor política social'), HERO('+14.722', 'puestos de trabajo'),
    LN([('+10,3%', 'de empleo privado entre noviembre de 2023 y septiembre de 2026'), ('+22,7%', 'de crecimiento del producto bruto provincial entre 2023 y 2025'),
        ('186', 'nuevas empresas radicadas'), ('5,4%', 'de desocupación, frente al 8,3% del total de ciudades medidas')]),
    '<p class="nt2">Desocupación: INDEC, EPH, 3.er trimestre de 2026, Neuquén-Plottier y 31 aglomerados.</p>') +
    FG('img/comunidadv2/trabajo-v1.webp', 'Trabajadores en una obra de veredas', '46% 50%') + '</section>')
# 19 · con las empresas
S.append('<section id="operadoras" class="s os">' + TX(
    K('Trabajo', 'Con las empresas'), H2('Vaca Muerta crece', 'y Neuquén crece con ella'), HERO('5', 'compromisos que les exigimos a las operadoras'),
    LN([('Emplea Neuquén', 'para acercar a los neuquinos al trabajo'), ('Instituto', 'Vaca Muerta: formación para la industria del petróleo y el gas')])) +
    '<ol class="opr">' + ''.join(f'<li><em>{i + 1}</em><b>{b}</b><span>{s}</span></li>' for i, (b, s) in enumerate([
        ('Becas', 'Aportan para que más chicos estudien'), ('Rutas', 'Convenio para financiar infraestructura'), ('Empresas locales', 'Más contratación de proveedores neuquinos'),
        ('Agua', 'Uso responsable del recurso'), ('Formación', 'Capacitación para el empleo')])) + '</ol></section>')
# 20 · menos pobreza
S.append('<section id="pobreza" class="s violeta">' + TX(
    K('Trabajo', 'Menos pobreza'), H2('La pobreza en los hogares,', 'a la mitad'), HERO('−50%', 'de hogares pobres, desde el inicio de la gestión a junio de 2026'),
    LN([('−71%', 'de hogares indigentes, en el mismo período'), ('30.000 → 5.400', 'programas sociales: auditados y con pase al empleo formal')])) +
    FG('img/comunidadv2/social-v1.webp', 'Manos de una vecina', '52% 50%') + '</section>')
# 21 · deuda
S.append('<section id="deuda" class="s blanco gr">' + TX(
    K('Cuentas claras', 'Deuda'), H2('Ordenamos la casa', 'para que alcance'), HERO('52%', 'de la deuda heredada, ya amortizada'),
    LN([('83% → 22%', 'bajó el peso del financiamiento sobre los ingresos, de 2023 a 2026'), ('U$S 350 M', 'en contratos renegociados'),
        ('17', 'empresas por licitación, antes eran 2 o 3'), ('2.º', 'en el ranking fiscal, antes 20.º')])) +
    '<div class="deu"><h3>Deuda pública heredada, en U$S M</h3>' + cols([('1.263', 100, 'dic-23', ''), ('806', 63.8, '2025', ''), ('606', 48, '2026', ''), ('423', 33.5, '2027', 'py'), ('251', 19.9, '2028', 'py'),
        ('131', 10.4, '2029', 'py'), ('81', 6.4, '2030', 'py')]) + '<p>De 2027 a 2030, proyección. Con los compromisos nuevos, la deuda vigente al 2030 está proyectada en U$S 1.288 M, con un financiamiento equivalente al 17% de los ingresos.</p></div></section>')
# 22 · ficha limpia
S.append('<section id="ficha" class="s verde">' + TX(
    K('Cuentas claras', 'Ficha limpia'), H2('Para gobernar,', 'ficha limpia'), HERO('Ya es ley', 'quien tiene condena en segunda instancia por delitos dolosos no puede ocupar cargos provinciales', cnt=False),
    LN([('−87%', 'de planta política'), ('Fin', 'de las jubilaciones de privilegio'), ('24.600', 'bajas de planes sociales, tras auditoría'), ('Cero coima', 'reglas claras para todos')])) +
    FG('img/comunidadv2/ficha-v1.webp', 'Rolando Figueroa hablando en un atril', '62% 40%') + '</section>')
# 23 · energía (barril)
def barril():
    cx, rx, ry, y0, y1 = 190, 150, 34, 74, 640
    partes = [(31, '#ffffff', '#2f0c66', 'Costo de producción'), (29, '#5a1fb0', '#fff', 'Inversores'), (17, '#9b6be0', '#fff', 'Tesoro Nacional'),
              (10, '#25d0c6', '#2f0c66', 'Impuestos nacionales|coparticipables'), (13, '#00f57a', '#2f0c66', 'Provincia del Neuquén')]
    x0, x1 = cx - rx, cx + rx; y = y0; segs = []; labs = []
    for i, (p, fondo, tinta, nom) in enumerate(partes):
        h = (y1 - y0) * p / 100; ya, yb = y, y + h
        d = f'M{x0} {ya}C{x0} {ya + ry * 1.33} {x1} {ya + ry * 1.33} {x1} {ya}L{x1} {yb}C{x1} {yb + ry * 1.33} {x0} {yb + ry * 1.33} {x0} {yb}Z'
        neu = ' neu' if i == 4 else ''
        segs.append(f'<g class="sgm{neu}" style="--i:{4 - i}"><path d="{d}" fill="{fondo}" stroke="#2f0c66" stroke-opacity=".18" stroke-width="2"/>'
                    f'<text class="pc" x="{cx}" y="{(ya + yb) / 2 + ry * .75 + 12}" fill="{tinta}">{p}%</text></g>')
        cy = (ya + yb) / 2 + ry * .75
        labs.append(f'<g class="lbs" style="--i:{i}"><path d="M{x1 + 14} {cy}h34" stroke="#fff" stroke-opacity=".5" stroke-width="2"/><text class="lb{" g" if i == 4 else ""}" x="{x1 + 58}" y="{cy + 8 - (14 if "|" in nom else 0)}">' + ''.join(f'<tspan x="{x1 + 58}" dy="{0 if j == 0 else 28}">{t}</tspan>' for j, t in enumerate(nom.split("|"))) + '</text></g>')
        y = yb
    tapa = f'<ellipse cx="{cx}" cy="{y0}" rx="{rx}" ry="{ry}" fill="#fff" stroke="#2f0c66" stroke-opacity=".18" stroke-width="2"/><ellipse cx="{cx + 36}" cy="{y0 - 3}" rx="26" ry="8" fill="#00f57a"/>'
    return (f'<svg viewBox="0 0 740 720" role="img" aria-label="Reparto de cada barril exportado: 31% costo de producción, 29% inversores, 17% Tesoro Nacional, 10% impuestos nacionales coparticipables y 13% para la Provincia del Neuquén">'
            + ''.join(reversed(segs)) + tapa + ''.join(labs) + '</svg>')
S.append('<section id="energia" class="s os">' + TX(
    K('Cuentas claras', 'Energía'), H2('Lo que es de Neuquén', 'vuelve a su gente'), HERO('13%', 'de cada barril exportado se hace becas, rutas, escuelas y hospitales'),
    LN([('73%', 'del petróleo del país sale de Neuquén'), ('U$S 4.304 M', 'exportados en el primer semestre de 2026'), ('U$S 2.083 M', 'de regalías en 2026: eran 1.782 en 2025'),
        ('×2', 'serían las regalías en 2030, según la proyección con RIGI')])) + '<div class="bq">' + barril() + '</div></section>')
# 24 · GNL
def tli(a, tag, t, p): return f'<li><span class="yr">{a}</span><em>{tag}</em><b>{t}</b><p>{p}</p></li>'
S.append('<section id="gnl" class="s violeta gn"><img class="bgp" src="img/comunidadv2/gnl-v1.webp" alt="" loading="lazy">' + TX(
    K('Cuentas claras', 'Energía al mundo'), H2('De Vaca Muerta', 'al mundo'), HERO('GNL', 'gas neuquino, en barcos, para venderle al mundo', cnt=False),
    LN([('U$S 275 M', 'más de ingresos para la Provincia en 2028'), ('U$S 735 M', 'más en 2029'), ('U$S 1.408 M', 'más en 2030')]),
    '<p class="nt2">Ingresos adicionales por año, proyección oficial con RIGI.</p>') +
    '<div class="tl"><h3>Tres proyectos que abren el Atlántico</h3><ol>' +
    tli('2027', 'Petróleo', 'Oleoducto VMOS', '437 km y 90% de avance. Primer embarque previsto para marzo.') +
    tli('Fin de 2027', 'GNL', 'Southern Energy', 'Gasoducto de 472 km desde Tratayén, Neuquén, y dos barcos que licúan el gas.') +
    tli('2030', 'GNL', 'Argentina LNG', 'El de mayor escala: dos barcos de 6 millones de toneladas por año cada uno.') +
    '</ol><p class="nt3">Proyectos privados, con terminales en la costa de Río Negro. Fechas previstas a diciembre de 2026.</p></div></section>')
# 25 · El desafío
gente = ''.join(f'<i class="{"e" if i < 40 else ""}" style="--i:{i}"></i>' for i in range(210))
S.append('<section id="desafio" class="s violeta dz">' + TX(
    K('Cuentas claras', 'El desafío'), H2('Neuquén crece,', 'y nos preparamos'), HERO('21.000', 'nuevos neuquinos en 2025'),
    LN([('4.000', 'son niños en edad escolar'), ('58.000', 'nuevos habitantes desde el último censo'), ('160', 'aulas nuevas por año para la demanda'),
        ('+26.000', 'habitantes más, proyectados para 2026'), ('+35.000', 'proyectados para 2027'), ('5 veces', 'más rápido que la media nacional')])) +
    f'<div class="gente"><h3>Cada cuadrito son 100 personas</h3><div class="pp aw" aria-hidden="true">{gente}</div>'
    '<p class="lgn"><span class="e">En edad escolar</span><span>Resto de los nuevos habitantes de 2025</span></p></div></section>')
# 26 · cierre
S.append('''<section id="cierre" class="cv fin">
  <img src="img/comunidadv2/cierre-v3.webp" alt="Rolando Figueroa sentado, sonriendo, con las montañas de fondo" loading="lazy">
  <i class="t"></i><i class="v"></i>
  <div><h2>Es un desafío<br><b>generacional</b></h2><p>Lo construimos entre todos, para nuestros hijos y nietos.</p></div>
</section>''')

# ───────────────────────── JS
JS = r'''
{
const pl=[...document.querySelectorAll('main > *')],up=document.querySelector('.up'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const act=()=>{let k=0;pl.forEach((p,i)=>{if(p.getBoundingClientRect().top<innerHeight/2)k=i});return k};
const ver=()=>up.classList.toggle('on',act()>1);addEventListener('scroll',ver,{passive:true});ver();
// número de placa: «07 / 26» y la dirección #07 (se puede entrar por número)
const nm=document.createElement('div');nm.className='num';nm.setAttribute('aria-hidden','true');document.body.appendChild(nm);
const hn=parseInt(location.hash.slice(1),10);   // se lee antes de que el contador reescriba la dirección
const dd=i=>String(i+1).padStart(2,'0');let ult=-1;
const marca=()=>{const k=act();if(k===ult||(hn>1&&ult<0&&k<hn-1&&!window.saltó))return;ult=k;nm.textContent=dd(k)+' / '+dd(pl.length-1);history.replaceState(null,'',k?'#'+dd(k):location.pathname)};
addEventListener('scroll',marca,{passive:true});marca();
if(hn>1&&pl[hn-1])addEventListener('load',()=>{window.saltó=1;pl[hn-1].scrollIntoView();marca();setTimeout(()=>pl[hn-1].scrollIntoView(),500)},{once:true});
// flechas y barra espaciadora: placa por placa
addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey)return;
 if(e.key==='f'||e.key==='F'){e.preventDefault();const d=document;if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d)}else{const r=d.documentElement;(r.requestFullscreen||r.webkitRequestFullscreen||(()=>{})).call(r)}return}
 const a=['ArrowRight','ArrowDown','PageDown'].includes(e.key),b=['ArrowLeft','ArrowUp','PageUp'].includes(e.key);
 if(!a&&!b||innerWidth<821)return;const n=pl[act()+(a?1:-1)];if(n){e.preventDefault();n.scrollIntoView()}});
// el dato grande cuenta de 0 al valor cada vez que la placa entra
const cuenta=(raiz,demora)=>raiz.querySelectorAll('[data-n]').forEach(el=>{
 if(!el.dataset.t)el.dataset.t=el.textContent;const t=el.dataset.t,m=t.match(/\d[\d.]*/);if(!m)return;const N=+m[0].replace(/\./g,'');
 cancelAnimationFrame(el.raf);el.textContent=t.replace(m[0],'0');const t0=performance.now()+demora+250;
 const f=n=>{const p=Math.min(1,Math.max(0,(n-t0)/1000)),v=Math.round(N*(1-(1-p)**3));el.textContent=p<1?t.replace(m[0],String(v).replace(/\B(?=(\d{3})+$)/g,'.')):t;if(p<1)el.raf=requestAnimationFrame(f)};el.raf=requestAnimationFrame(f)});
// entradas: cada pieza aparece cuando entra en pantalla, escalonada, y se rearma al salir (vuelve a animarse al volver)
if(!calm){
 document.documentElement.classList.add('js');
 const FADE='.k,.s h2,.cv h1,.cv h2,.cv p,.cv>img,.hero,.ln li,.sg,.nota,.nt2,.nt3,.nt,.cuad,.deu,.deu h3,.deu p,.bars .bar,.mz>div,#ejes>h2,.vs figure,.hbs h3,.vr h3,.it,.opr li,.lz .k,.lz h2,.lz .hero,.lz .ln,.dz .gente h3,.lgn,.tl h3,.tl .nt3,.vmr>img,.mp .lyd,.small';
 const CUSTOM='.fg,.tr,.cols,.hbs,.cv>.t,.cv>.v,.mp svg,.bq,.tl,.px,.pp';
 const todos=[...document.querySelectorAll(FADE+','+CUSTOM)];
 const sinhijos=e=>true;
 todos.forEach(e=>e.classList.add(e.matches(CUSTOM)&&!e.matches('.sg .tr,.bar .tr')?'aw':'rv'));
 // el .tr dentro de .sg/.bar se dibuja (aw), el contenedor aparece (a)
 document.querySelectorAll('.sg .tr,.bar .tr').forEach(e=>{e.classList.remove('rv');e.classList.add('aw')});
 document.querySelectorAll('.cv>img').forEach(e=>{e.classList.remove('aw');e.classList.add('rv')});
 const entra=new IntersectionObserver(es=>{let i=0;es.filter(x=>x.isIntersecting&&!x.target.classList.contains('in')).forEach(x=>{const e=x.target,d=Math.min(i++*85,1100);
   e.style.setProperty('--d',d);e.classList.add('in');cuenta(e,d)})},{rootMargin:'0px 0px -9% 0px'});
 const sale=new IntersectionObserver(es=>es.forEach(x=>{if(!x.isIntersecting)x.target.classList.remove('in')}),{rootMargin:'0px'});
 todos.filter(e=>!e.matches('.cv>.t,.cv>.v')).forEach(e=>{entra.observe(e);sale.observe(e)});
 // las franjas recortadas (clip-path) no cuentan como visibles: se disparan desde su sección
 const cvIO=new IntersectionObserver(es=>es.forEach(x=>{x.target.querySelectorAll(':scope>.t,:scope>.v').forEach((e,j)=>{
   if(x.isIntersecting){e.style.setProperty('--d',j*120);e.classList.add('in')}else e.classList.remove('in')})}),{threshold:.12});
 document.querySelectorAll('main>.cv').forEach(e=>cvIO.observe(e));
}else{document.querySelectorAll('.hero,.mz [data-n]').forEach(e=>{});}
// videos: andan solo cuando se ven
const vio=new IntersectionObserver(es=>es.forEach(x=>x.isIntersecting?x.target.play().catch(()=>{}):x.target.pause()),{threshold:.2});
document.querySelectorAll('video').forEach(v=>{if(calm)v.removeAttribute('loop');else vio.observe(v)});
'''
JS = JS.replace("}else{document.querySelectorAll('.hero,.mz [data-n]').forEach(e=>{});}", '}')
JS = JS.replace(" const sinhijos=e=>true;\n", '')
JS += js_aulas + '\n}\n'

# ───────────────────────── armado
cuerpo = '\n'.join(S)
cuerpo = cuerpo.replace('<section id="inicio"', '<section id="inicio"')
h = ('<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
     '<title>Sigamos cambiando Neuquén · Rendición de cuentas</title>\n'
     '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
     '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300..800&display=swap" rel="stylesheet">\n'
     '<style>\n' + css + CSS2 + '</style></head><body>\n<main>\n' + cuerpo + '\n</main>\n<a class="up" href="#ejes">Índice</a>\n<script>' + JS + '</script>\n</body></html>\n')
h = re.sub(r'(U\$S|\$) ([0-9][0-9.]*) M\b', '\\1\u00a0\\2\u00a0M', h)   # montos con espacios duros
refs = sorted(set(re.findall(r'(?:img|video)/comunidadv2/[A-Za-z0-9_.\-]+', h)))
for r in refs:
    assert (SCROLL / r).is_file(), r
(SCROLL / 'comunidadv2.html').write_text(h, encoding='utf-8')
print(f'scroll/comunidadv2.html: {len(h) // 1024} KB, {len(S)} placas, {len(refs)} medios')
