from typing import Any

from django.views import generic

from index.models import Article, Project

# Create your views here.


class IndexView(generic.ListView):
    template_name = "index/index.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        content = super().get_context_data(**kwargs)

        content["project_list"] = Project.objects.all()
        content["article_list"] = Article.objects.all()

        return content

    def get_queryset(self):
        return Article.objects.order_by("-pub_date")[:5]
