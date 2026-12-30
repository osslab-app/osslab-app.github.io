"""Laboratorios de sprint: /lab/<seccion>/ es la demo encerrada en una sola sección del alumno."""
import os
import shutil
import tempfile

import pytest

from test_demo_en_vivo import _demo_copy, ev, ROOT

LABS = {'hoy': 'hoy87', 'tecnicas': 'tecn', 'academia': 'acad87', 'yo': 'yo87'}


def _lab_copy(d, k):
    src = open(os.path.join(ROOT, 'lab', k, 'index.html')).read()
    demo = os.path.join(d, 'demo')
    os.makedirs(demo, exist_ok=True)
    _demo_copy(d)  # deja demo/index.html con el gancho de pruebas
    hooked = open(os.path.join(demo, 'index.html')).read()
    lab = '<script>window.OSS_LAB="%s";' % k
    i = hooked.index('<meta name="robots" content="noindex">') + len('<meta name="robots" content="noindex">')
    os.makedirs(os.path.join(d, 'lab', k), exist_ok=True)
    out = os.path.join(d, 'lab', k, 'index.html')
    open(out, 'w').write(hooked[:i] + lab + '</script>' + hooked[i:])
    assert lab in src, 'el build marca la sección del laboratorio'
    return out


@pytest.mark.parametrize('k', list(LABS))
def test_laboratorio_encerrado_en_su_seccion(browser, k):
    d = tempfile.mkdtemp(prefix='osslab_lab_')
    try:
        out = _lab_copy(d, k)
        ctx = browser.new_context(viewport={'width': 390, 'height': 844})
        ctx.route('**/*.supabase.co/**', lambda r: r.abort())
        ctx.route('**/fonts.g*/**', lambda r: r.abort())
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + out + '?como=alumno')
        pg.wait_for_timeout(5500)
        assert ev(pg, 'S.tab') == LABS[k]
        assert pg.locator('.st87-lab').count() == 1
        assert pg.locator('nav.st87-bar, .st87-side').count() == 0, 'Sin navegación a otras secciones'
        # aunque se intente ir a otra sección, vuelve a la suya
        otra = 'tecn' if LABS[k] != 'tecn' else 'hoy87'
        ev(pg, "(()=>{S.tab='%s';render()})()" % otra)
        assert ev(pg, 'S.tab') == LABS[k]
        assert errs == [], errs
        ctx.close()
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_piezas_del_alumno_en_el_build():
    for n in ['hoy', 'tecnicas', 'academia', 'yo', 'shell']:
        assert os.path.exists(os.path.join(ROOT, 'source', 'alumno', n + '.js'))
        assert os.path.exists(os.path.join(ROOT, 'source', 'alumno', n + '.css'))
    h = open(os.path.join(ROOT, 'demo', 'index.html')).read()
    assert 'function st87Tec(' in h and '@@ALUMNO_JS@@' not in h and '@@ALUMNO_CSS@@' not in h
    assert os.path.exists(os.path.join(ROOT, 'lab', 'index.html'))
