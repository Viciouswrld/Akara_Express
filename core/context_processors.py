from .models import BusinessInfo


def business_info(request):
    """Makes business info available in every template as `business`."""
    return {"business": BusinessInfo.load()}
