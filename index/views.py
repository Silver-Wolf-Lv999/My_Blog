from django.views import generic

from index.models import Article

# Create your views here.

class IndexView(generic.ListView):
    template_name = 'index/index.html'
    context_object_name = 'article_list'

    def get_queryset(self):
        return Article.objects.order_by("-pub_date")[:5]