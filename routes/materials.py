from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from flask import Blueprint, render_template, send_file, send_from_directory, abort, url_for

materials_bp = Blueprint('materials', __name__)
ROOT = Path(__file__).resolve().parents[1] / 'generated'
GROUPS = ('pdf', 'posters', 'cards', 'qr')

def available():
    return [p for group in GROUPS for p in sorted((ROOT / group).glob('*')) if p.is_file() and p.suffix.lower() in ('.pdf', '.png')]

@materials_bp.get('/materials')
def materials():
    return render_template('materials.html', files=[p.relative_to(ROOT).as_posix() for p in available()])

@materials_bp.get('/materials/file/<path:filename>')
def download_material(filename):
    if filename not in {p.relative_to(ROOT).as_posix() for p in available()}:
        abort(404)
    return send_from_directory(ROOT, filename, as_attachment=True)

@materials_bp.get('/materials/download')
def download_all():
    # Use bundled print assets; build current QR images in memory, never write on public requests.
    import qrcode
    archive = BytesIO()
    with ZipFile(archive, 'w', ZIP_DEFLATED) as bundle:
        for p in available():
            if p.parent.name != 'qr':
                bundle.write(p, p.relative_to(ROOT).as_posix())
        for name, endpoint in [('safe-exhibition.png','qr.qr_safe'), ('training-qr.png','qr.qr_training')]:
            image = BytesIO()
            qrcode.make(url_for(endpoint, _external=True)).save(image, format='PNG')
            bundle.writestr('qr/' + name, image.getvalue())
    archive.seek(0)
    return send_file(archive, mimetype='application/zip', as_attachment=True, download_name='CLICK-Exhibition-Materials.zip')
