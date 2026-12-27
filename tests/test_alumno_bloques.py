"""v86 · App de alumno ordenada como la de academia (de momento solo en /demo/).

Índice por bloques (Inicio, 1·Entrenar hoy, 2·Tu plan, 3·Técnica, 4·Progreso, academia y comunidad, cuenta),
fila deslizable arriba en el móvil y barra lateral en pantallas anchas; sin barra inferior.
La app real (fuera de la demo) no cambia.
"""
import os
import shutil
import tempfile

from test_demo_en_vivo import _demo_copy, ev, ROOT


def _abrir(browser, vw):
    d = tempfile.mkdtemp(prefix='osslab_v86_')
    os.makedirs(os.path.join(d, 'demo'))
    _demo_copy(d)
    ctx = browser.new_context(viewport=vw)
    ctx.route('**/*.supabase.co/**', lambda r: r.abort())
    ctx.route('**/fonts.g*/**', lambda r: r.abort())
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.errors = errs
    pg.goto('file://' + os.path.join(d, 'demo', 'index.html') + '?como=alumno')
    pg.wait_for_timeout(5500)
    return pg, ctx, d


def _ir(pg, k):
    pg.evaluate(f"document.querySelector('[data-act=tab][data-v={k}]').click()")
    pg.wait_for_timeout(300)


def test_movil_indice_arriba_y_bloques(browser):
    pg, ctx, d = _abrir(browser, {'width': 390, 'height': 844})
    try:
        assert ev(pg, "S.tab") == 'inicio', 'Entra por el Inicio'
        assert ev(pg, "document.body.classList.contains('st86')")
        assert pg.locator('nav.tabbar').count() == 0, 'Sin barra inferior'
        assert pg.locator('.st86-chips .st86-ni').count() == 9
        # 4 bloques numerados que llevan a su sección
        assert pg.locator('.st86-b').count() == 4
        for k in ['hoy', 'plan', 'tec', 'prog']:
            _ir(pg, 'inicio')
            pg.evaluate(f"document.querySelector('.st86-b[data-v={k}]').click()")
            pg.wait_for_timeout(300)
            assert ev(pg, 'S.tab') == k
            assert pg.locator('.st86-chips .st86-ni.on').get_attribute('data-v') == k
        # «Sesión de hoy» ya no repite tareas ni academia: tienen su propia sección
        _ir(pg, 'hoy')
        assert pg.locator('.scr #tk70').count() == 0 and pg.locator('.scr #ac85').count() == 0
        _ir(pg, 'tareas')
        assert pg.locator('.scr #tk70').count() == 1
        assert pg.locator('.st86-h h2').inner_text().strip() == 'Tareas del profe'
        _ir(pg, 'acad86')
        assert pg.locator('.scr #ac85').count() == 1
        _ir(pg, 'perfil86')
        assert pg.locator('.scr').inner_text().find('Mi academia') >= 0
        assert pg.errors == [], pg.errors
    finally:
        ctx.close()
        shutil.rmtree(d, ignore_errors=True)


def test_escritorio_barra_lateral(browser):
    pg, ctx, d = _abrir(browser, {'width': 1280, 'height': 800})
    try:
        side = pg.locator('.st86-side')
        assert side.is_visible() and pg.locator('.st86-chips').is_hidden()
        assert pg.locator('.st86-side .st86-nh').count() == 7, 'Grupos con título, como en la academia'
        box = side.bounding_box()
        assert box['width'] >= 240
        pg.evaluate("document.querySelector('.st86-side [data-v=prog]').click()")
        pg.wait_for_timeout(300)
        assert ev(pg, 'S.tab') == 'prog'
        assert pg.errors == [], pg.errors
    finally:
        ctx.close()
        shutil.rmtree(d, ignore_errors=True)


def test_app_real_sin_cambios(app):
    """Fuera de la demo sigue la barra inferior de siempre."""
    app.onboarding()
    app.ev("(()=>{S.tab='hoy';render()})()")
    app.pg.wait_for_timeout(300)
    assert app.pg.locator('nav.tabbar').count() == 1
    assert app.pg.locator('.st86-side, .st86-chips').count() == 0
    assert not app.ev("document.body.classList.contains('st86')")
    assert app.errors == []
