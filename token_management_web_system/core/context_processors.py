def global_settings(request):
    return {
        "organisation_name": request.session.get('organisation_name', 'Token Management System'),
    }
