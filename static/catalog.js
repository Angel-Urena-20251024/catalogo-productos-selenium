const $ = id => document.getElementById(id);
const money = new Intl.NumberFormat('es-DO', {style: 'currency', currency: 'DOP'});
let editing = null;
let pendingDelete = null;
let loadSequence = 0;
function notice(message, error = false) {
  $('notice').textContent = message;
  $('notice').classList.toggle('error', error);
}
async function api(url, method = 'GET', data) {
  const response = await fetch(url, {method,
    headers: data ? {'Content-Type': 'application/json'} : {},
    body: data ? JSON.stringify(data) : undefined});
  const result = await response.json();
  if (response.status === 401) window.location.assign('/login');
  if (!response.ok) throw new Error(result.error || 'No se pudo completar la operación.');
  return result;
}
function reset() {
  editing = null;
  $('product-form').reset();
  $('form-title').textContent = 'Nuevo producto';
  $('save').textContent = 'Guardar producto';
  $('cancel').hidden = true;
}
async function load() {
  const sequence = ++loadSequence;
  try {
    const q = $('query').value.trim();
    const products = await api(q ? '/api/search?q=' + encodeURIComponent(q) : '/api/products');
    if (sequence !== loadSequence) return;
    $('rows').replaceChildren();
    for (const product of products) {
      const tr = document.createElement('tr');
      tr.dataset.id = product.id;
      for (const [index, text] of [product.name, money.format(product.price), product.stock].entries()) {
        const td = document.createElement('td');
        if (index === 0) td.className = 'product-name';
        td.textContent = text;
        tr.append(td);
      }
      const actions = document.createElement('td');
      const edit = document.createElement('button');
      edit.textContent = 'Editar'; edit.className = 'secondary edit';
      edit.addEventListener('click', () => {
        editing = product.id;
        $('name').value = product.name; $('price').value = product.price; $('stock').value = product.stock;
        $('form-title').textContent = 'Editar producto'; $('save').textContent = 'Guardar cambios';
        $('cancel').hidden = false; notice('Editando «' + product.name + '».'); $('name').focus();
      });
      const remove = document.createElement('button');
      remove.textContent = 'Eliminar'; remove.className = 'danger remove';
      remove.addEventListener('click', () => {
        pendingDelete = product;
        $('delete-name').textContent = product.name;
        $('delete-dialog').showModal();
      });
      actions.append(edit, remove); tr.append(actions); $('rows').append(tr);
    }
    $('count').textContent = products.length === 1 ? '1 producto' : products.length + ' productos';
    if (!products.length) {
      const tr = document.createElement('tr'), td = document.createElement('td');
      td.colSpan = 4; td.className = 'empty';
      td.textContent = q ? 'No hay productos que coincidan.' : 'Todavía no hay productos. Registra el primero.';
      tr.append(td); $('rows').append(tr);
    }
  } catch (error) { notice(error.message, true); }
}
$('product-form').addEventListener('submit', async event => {
  event.preventDefault();
  const name = $('name').value.trim(), price = $('price').value, stock = $('stock').value;
  if (!name || name.length > 100) { notice('El nombre debe tener entre 1 y 100 caracteres.', true); return; }
  if (!price || !Number.isFinite(Number(price)) || Number(price) < 0 || Number(price) > 9999999 || !/^\d+(\.\d{1,2})?$/.test(price)) {
    notice('El precio debe estar entre 0 y 9999999 y tener como máximo dos decimales.', true); return;
  }
  if (!stock || !Number.isInteger(Number(stock)) || Number(stock) < 0 || Number(stock) > 1000000) {
    notice('Las existencias deben ser un entero entre 0 y 1000000.', true); return;
  }
  const wasEditing = editing !== null;
  $('save').disabled = true;
  try {
    await api(wasEditing ? '/api/products/' + editing : '/api/products', wasEditing ? 'PUT' : 'POST', {name, price, stock: Number(stock)});
    reset(); await load(); notice(wasEditing ? 'Producto actualizado correctamente.' : 'Producto guardado correctamente.');
  } catch (error) { notice(error.message, true); }
  finally { $('save').disabled = false; }
});
$('cancel').addEventListener('click', () => { reset(); notice('Edición cancelada.'); });
$('search').addEventListener('submit', event => { event.preventDefault(); notice(''); load(); });
$('all').addEventListener('click', () => { $('query').value = ''; notice(''); load(); });
$('delete-cancel').addEventListener('click', () => { $('delete-dialog').close(); pendingDelete = null; notice('Eliminación cancelada. El producto se conserva.'); });
$('delete-dialog').addEventListener('cancel', () => { pendingDelete = null; notice('Eliminación cancelada. El producto se conserva.'); });
$('delete-confirm').addEventListener('click', async () => {
  if (!pendingDelete) return;
  const id = pendingDelete.id;
  $('delete-confirm').disabled = true;
  try {
    await api('/api/products/' + id, 'DELETE');
    if (editing === id) reset();
    $('delete-dialog').close(); pendingDelete = null; await load(); notice('Producto eliminado correctamente.');
  } catch (error) { $('delete-dialog').close(); pendingDelete = null; notice(error.message, true); }
  finally { $('delete-confirm').disabled = false; }
});
$('logout').addEventListener('click', async () => {
  try { await api('/api/logout', 'POST'); window.location.assign('/login'); }
  catch (error) { notice(error.message, true); }
});
load();
