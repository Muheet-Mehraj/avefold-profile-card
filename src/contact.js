const email = document.querySelector('#email');
const copyLabel = document.querySelector('#copy span');
let reset;

async function copyEmail() {
  clearTimeout(reset);
  try {
    await navigator.clipboard.writeText(email.textContent);
    copyLabel.textContent = 'Copied!';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(email);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    copyLabel.textContent = 'Copy manually';
  }
  reset = setTimeout(() => copyLabel.textContent = 'Copy email', 3000);
}

function field(id) {
  return document.getElementById(id).textContent
    .replace(/[\\;,]/g, '\\$&').replace(/\r?\n/g, '\\n');
}

function saveContact() {
  const card = [
    'BEGIN:VCARD', 'VERSION:3.0',
    'N:' + field('last') + ';' + field('first') + ';;;',
    'FN:' + field('first') + ' ' + field('last'),
    'TITLE:' + field('role'), 'EMAIL:' + field('email'), 'END:VCARD', ''
  ].join('\r\n');
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob([card], {type:'text/vcard;charset=utf-8'}));
  link.download = document.querySelector('h1').textContent.replaceAll(' ', '-') + '.vcf';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
}

document.querySelector('#copy').onclick = copyEmail;
document.querySelector('#save').onclick = saveContact;
