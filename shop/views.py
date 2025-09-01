from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, CartItem
from .forms import ProductForm, SearchForm
from django.contrib.auth.forms import UserCreationForm
from .models import Order, OrderItem

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "shop/layout/register.html", {"form": form})

def home(request):
    products = Product.objects.all().order_by("-id")[:3]
    return render(request, "shop/layout/home.html", {"products": products})

class ProductListView(ListView):
    model = Product
    template_name = "shop/layout/product_list.html"
    context_object_name = "products"

    def get_queryset(self):
        queryset = Product.objects.all()
        query = self.request.GET.get("query")
        category = self.request.GET.get("category")

        if query:
            queryset = queryset.filter(name__icontains=query)
        if category:
            queryset = queryset.filter(category_id=category)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .models import Category
        context["categories"] = Category.objects.all()
        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = "shop/layout/product_detail.html"

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if product.stock < 1:
        messages.error(request, "This product is out of stock.")
        return redirect("product_list")
    
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    messages.success(request, f"{product.name} added to cart.")
    return redirect("cart")

@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.subtotal() for item in cart_items)
    return render(request, "shop/layout/cart.html", {"cart_items": cart_items, "total": total})

@login_required
def remove_from_cart(request, pk):
    cart_item = get_object_or_404(CartItem, pk=pk, user=request.user)
    cart_item.delete()
    messages.success(request, "Item removed from cart.")
    return redirect("cart")

@login_required
def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items:
        messages.warning(request, "Your cart is empty.")
        return redirect("product_list")

    total = sum(item.subtotal() for item in cart_items)

    order = Order.objects.create(user=request.user, total=total)

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    cart_items.delete()

    messages.success(request, f"Order #{order.id} placed successfully! Total: ${total}")
    return redirect("home")


