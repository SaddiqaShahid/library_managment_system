from django.shortcuts import redirect
from functools import wraps

def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if "user_id" not in request.session or request.session.get("role") not in allowed_roles:
                return redirect("login")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
