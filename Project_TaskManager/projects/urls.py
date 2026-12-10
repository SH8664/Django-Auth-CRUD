from django.urls import path 
from .views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")

urlpatterns = router.urls

urlpatterns.append(
    path(
        "projects/<int:project_pk>/tasks/",
        TaskViewSet.as_view({"get": "list", "post": "create"}),
        name="project-tasks",
    )
    )

urlpatterns.append(
    path(
        "tasks/<int:pk>/",
        TaskViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="task-detail",
    ))

from django.urls import get_resolver


# def show(patterns, prefix=""):
#     for p in patterns:
#         if hasattr(p, "url_patterns"):          # include(...) group
#             show(p.url_patterns, prefix + str(p.pattern))
#         else:
#             print(prefix + str(p.pattern), "->", p.callback.__name__, f"[{p.name}]")

# # show(get_resolver().url_patterns)