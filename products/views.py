from django.shortcuts import render, get_object_or_404
from django.views import generic

from .models import Product
from core.models import SliderBanners, SideBanners, MiddleBanners
from categories.models import Category
from django.db.models import Q

def home_view(request):
    products = Product.objects.newest().select_related("discount")[:15]
    discounted_products = Product.objects.discounted().select_related("discount")[:15]
    physical_products = Product.objects.filter(type=Product.Type.PHYSICAL).select_related("discount")[:15]
    gift_cards = Product.objects.filter(type=Product.Type.GIFT_CARD).select_related("discount")[:15]
    slider_banners = SliderBanners.objects.all()[:5]
    side_banners = SideBanners.objects.all()[:2]
    middle_banners = MiddleBanners.objects.all()[:2]

    return render(request, 'products/home.html', context={
        'newest_products': products,
        'discounted_products': discounted_products,
        'physical_products': physical_products,
        'gift_cards':gift_cards,
        'slider_banners': slider_banners,
        'side_banners': side_banners,
        'middle_banners': middle_banners,
        'categories': Category.objects.filter(image__isnull=False)[:6],
    })


class ProductListView(generic.ListView):
    model = Product
    paginate_by = 30
    template_name = 'products/product_list.html'


    def get_queryset(self):
        queryset = Product.objects.active()

        category_slug = self.request.GET.get('category', None)
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        min_price = self.request.GET.get('min_price', None)
        max_price = self.request.GET.get('max_price', None)
        if min_price and max_price:
            queryset = queryset.filter(price__gte=min_price, price__lte=max_price)
        available = self.request.GET.get('available', None)
        if available:
            queryset = queryset.filter(status=Product.STATUS.available)
        special = self.request.GET.get('special', None)
        if special:
            queryset = queryset.filter(discount__isnull=False)

        sort_query = self.request.GET.get('sort_query', None)
        sort_query_map = {
            'newest': lambda: Product.objects.newest(),
            'best-sell': lambda: Product.objects.active().order_by('total_sell'),
            'most-expensive': lambda: Product.objects.most_expensive(),
            'cheapest': lambda: Product.objects.cheapest(),
            'discounted': lambda: Product.objects.discounted(),
        }
        if sort_query in sort_query_map:
            queryset = sort_query_map[sort_query]()
        search = self.request.GET.get('q', None)
        if search:
            queryset = queryset.filter(Q(title__icontains=search) | Q(description__icontains=search))
        return queryset

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super(ProductListView, self).get_context_data(**kwargs)
        context['categories'] = Category.objects.filter(image__isnull=False)
        context["search_form"] = True
        return context



class ProductDetailView(generic.DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'



    def get_queryset(self):
        return (
            Product.objects
            .prefetch_related('images', 'capacity', 'features')
        )

    def get_context_data(self, **kwargs):
        context = super(ProductDetailView, self).get_context_data(**kwargs)
        context['related_products'] = Product.objects.filter(category=context['product'].category).exclude(slug=context['product'].slug)
        return context