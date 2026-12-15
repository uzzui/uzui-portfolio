// Faixas .rola (menu de seções, grade de exemplos): mostra o degradê na borda
// direita enquanto ainda há conteúdo escondido, para indicar que dá para arrastar.
for (const el of document.querySelectorAll('.rola')) {
  const atualiza = () => el.classList.toggle('no-fim', el.scrollLeft + el.clientWidth < el.scrollWidth - 2);
  el.addEventListener('scroll', atualiza, {passive: true});
  new ResizeObserver(atualiza).observe(el);
  atualiza();
}
