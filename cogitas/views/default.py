import colander
import deform
import sqlalchemy as sa
from pyramid.response import Response
from pyramid.view import view_config

from .. import models


class CadastroSchema(colander.MappingSchema):
    nome = colander.SchemaNode(
        colander.String(),
        title="Nome Completo",
        validator=colander.Length(min=3)
    )
    idade = colander.SchemaNode(
        colander.Int(),
        title="Idade",
        default=18
    )


@view_config(route_name='home', renderer='cogitas:templates/mytemplate.jinja2')
def my_view(request):
    try:
        query = sa.select(models.MyModel).where(models.MyModel.name == 'one')
        one = request.dbsession.execute(query).scalar_one()
    except sa.exc.SQLAlchemyError:
        return Response(db_err_msg, content_type='text/plain', status=500)

    schema = CadastroSchema()
    form = deform.Form(schema, buttons=('enviar',))
        
    if 'enviar' in request.POST:
        controles = request.POST.items()
        try:
            dados_validados = form.validate(controles)
            return Response(f"Sucesso! Dados recebidos: {dados_validados}")
        except deform.ValidationFailure as e:
            # Re-renderiza o formulário destacando os erros
            return Response(e.render())
        
        # Renderiza o formulário vazio no GET
    html_form = form.render()
    return {'one': one, 'project': 'cogitas', 'form': html_form}


db_err_msg = """\
Pyramid is having a problem using your SQL database.  The problem
might be caused by one of the following things:

1.  You may need to initialize your database tables with `alembic`.
    Check your README.txt for descriptions and try to run it.

2.  Your database server may not be running.  Check that the
    database server referred to by the "sqlalchemy.url" setting in
    your "development.ini" file is running.

After you fix the problem, please restart the Pyramid application to
try it again.
"""

@view_config(route_name='conta', renderer='cogitas:templates/conta.jinja2')
def conta(request):
    return {'project': 'cogitas'}

@view_config(route_name='criar', renderer='cogitas:templates/criar.jinja2')
def criar(request):
    return {'project': 'cogitas'}

@view_config(route_name='pensar', renderer='cogitas:templates/pensar.jinja2')
def pensar(request):
    return {'project': 'cogitas'}

@view_config(route_name='editar', renderer='cogitas:templates/editar.jinja2')
def editar(request):
    return {'project': 'cogitas'}