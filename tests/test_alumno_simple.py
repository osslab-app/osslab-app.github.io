"""v87 · App de alumno simplificada (de momento solo en /demo/).

La técnica vista en clase es el centro: 4 destinos (Hoy · Técnicas · Academia · Yo), historial de técnicas
de la academia por semanas, sin popups al abrir, sin karma, sin Tatami IQ ni Pro-Lab en la barra.
La app real (fuera de la demo) no cambia.
"""
import os
import shutil
import tempfile

from test_demo_en_vivo import _demo_copy, ev


def _abrir(browser, vw):
    d = tempfile.mkdtemp(prefix='osslab_v87_')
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


def _clic(pg, sel):
    pg.evaluate(f"document.querySelector('{sel}').click()")
    pg.wait_for_timeout(350)


def test_cuatro_destinos_y_sin_ruido(browser):
    pg, ctx, d = _abrir(browser, {'width': 390, 'height': 844})
    try:
        assert ev(pg, 'S.tab') == 'hoy87', 'Entra por Hoy'
        assert pg.locator('[role=dialog]').count() == 0, 'Ningún popup al abrir'
        bar = pg.locator('nav.st87-bar button')
        assert bar.count() == 4
        assert [b.strip() for b in bar.all_inner_texts()] == ['Hoy', 'Técnicas', 'Academia', 'Yo']
        assert pg.locator('header.bar .kbadge, header.bar .qziq, header.bar .placcess, header.bar .wbadge').count() == 0
        # Hoy: tu última clase con su técnica
        assert pg.locator('.st87-c .st87-tr').count() >= 1
        assert 'TU ÚLTIMA CLASE' in pg.inner_text('.scr').upper()
        # Academia y Yo
        _clic(pg, '[data-act=tab][data-v=acad87]')
        assert pg.locator('.scr #ac85').count() == 1 and pg.locator('.st87-sch li').count() >= 1
        _clic(pg, '[data-act=tab][data-v=yo87]')
        assert pg.locator('.st87-li').count() == 3
        _clic(pg, '.st87-li[data-v=plan]')
        assert ev(pg, 'S.tab') == 'plan'
        assert pg.locator('nav.st87-bar [aria-current=page]').inner_text().strip() == 'Yo'
        assert pg.errors == [], pg.errors
    finally:
        ctx.close()
        shutil.rmtree(d, ignore_errors=True)


def test_historial_de_tecnicas_de_la_academia(browser):
    pg, ctx, d = _abrir(browser, {'width': 390, 'height': 844})
    try:
        _clic(pg, '[data-act=tab][data-v=tecn]')
        hist = ev(pg, 'st87Hist().length')
        assert hist > 5, 'Las clases validadas por el profe llenan el historial'
        assert ev(pg, 'st87Hist().every(h=>h.ds<=iso(today()))')
        assert pg.locator('.st87-hd').count() >= 2, 'Agrupado por semanas'
        assert pg.locator('.st87-hd .st87-tr').count() >= 2
        # mismo dato que usa la validación de técnicas
        seen = ev(pg, 'JSON.stringify(tvSeen())')
        assert seen != '{}'
        # por estado y temáticas
        _clic(pg, '[data-act=st87-seg][data-v=est]')
        assert 'Practicando' in pg.inner_text('.scr')
        _clic(pg, '[data-act=st87-seg][data-v=tem]')
        assert ev(pg, 'S.tab') == 'tec'
        assert pg.locator('nav.st87-bar [aria-current=page]').inner_text().strip() == 'Técnicas'
        # abrir una técnica y su test
        _clic(pg, '[data-act=tab][data-v=tecn]')
        _clic(pg, '[data-act=st87-seg][data-v=hist]')
        tid = pg.locator('.st87-tb').first.get_attribute('data-v')
        _clic(pg, f'.st87-tb[data-v="{tid}"]')
        assert ev(pg, 'S.tecOpen') == tid
        _clic(pg, '[data-act=tab][data-v=tecn]')
        if pg.locator('.st87-test').count():
            _clic(pg, '.st87-test')
            assert ev(pg, '!!S.qzRun'), 'El test se abre'
        assert pg.errors == [], pg.errors
    finally:
        ctx.close()
        shutil.rmtree(d, ignore_errors=True)


def test_escritorio_barra_lateral(browser):
    pg, ctx, d = _abrir(browser, {'width': 1280, 'height': 800})
    try:
        assert pg.locator('.st87-side').is_visible()
        assert pg.locator('nav.st87-bar').is_hidden()
        _clic(pg, '.st87-side [data-v=tecn]')
        assert ev(pg, 'S.tab') == 'tecn'
        assert pg.errors == [], pg.errors
    finally:
        ctx.close()
        shutil.rmtree(d, ignore_errors=True)


def test_app_real_sin_cambios(app):
    """Fuera de la demo sigue la navegación de siempre."""
    app.onboarding()
    app.ev("(()=>{S.tab='hoy';render()})()")
    app.pg.wait_for_timeout(300)
    assert app.pg.locator('nav.tabbar').count() == 1 and app.pg.locator('nav.st87-bar').count() == 0
    assert app.pg.locator('.st87-side').count() == 0
    assert app.errors == []
