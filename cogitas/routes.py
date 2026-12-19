from pyramid.settings import asbool


def includeme(config):
    settings = config.get_settings()
    # Em desenvolvimento não deixamos o navegador guardar o CSS em cache,
    # senão as alterações em static/ só aparecem depois de 1 hora.
    dev = asbool(settings.get("pyramid.reload_templates", False))
    config.add_static_view("static", "static", cache_max_age=0 if dev else 3600)
    config.add_route("home", "/")
    config.add_route("conta", "/conta")
    config.add_route("criar", "/criar")
    config.add_route("pensar", "/pensar")
    config.add_route("editar", "/editar")
