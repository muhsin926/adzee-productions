const assets = [...document.querySelectorAll('.asset')];
const dialog = document.querySelector('.asset-dialog');
const viewer = dialog.querySelector('#viewer');
const counter = dialog.querySelector('.asset-count');
const navigation = dialog.querySelector('.asset-navigation');
let current = 0;
let trigger;

navigation.hidden = assets.length < 2;

function showAsset(index) {
  current = (index + assets.length) % assets.length;
  const link = assets[current];
  const isVideo = link.dataset.type === 'video';
  const media = document.createElement(isVideo ? 'video' : 'img');
  if (isVideo) {
    media.controls = true;
    media.playsInline = true;
    media.poster = link.querySelector('img').src;
    media.setAttribute('aria-label', link.getAttribute('aria-label'));
  } else {
    media.alt = link.getAttribute('aria-label');
  }
  media.src = link.href;
  viewer.replaceChildren(media);
  counter.textContent = `${current + 1} / ${assets.length}`;
}

assets.forEach((link, index) => {
  link.addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    trigger = link;
    showAsset(index);
    dialog.showModal();
  });
});

for (const button of navigation.querySelectorAll('button')) {
  button.addEventListener('click', () => showAsset(current + Number(button.dataset.step)));
}

dialog.addEventListener('keydown', (event) => {
  if (event.target instanceof HTMLVideoElement || assets.length < 2) return;
  const step = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
  if (!step) return;
  event.preventDefault();
  showAsset(current + step * (document.dir === 'rtl' ? -1 : 1));
});

dialog.addEventListener('close', () => {
  viewer.replaceChildren();
  trigger?.focus();
});
