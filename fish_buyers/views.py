from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Purchase, Bid, FishRequest
from .forms import PurchaseForm, BidForm, FishRequestForm
from fishing.models import Catch


@login_required
def marketplace(request):
    """Display marketplace with available catches for purchase"""
    catches = Catch.objects.filter(status='unsold').select_related('fisher').order_by('-created_at')

    # Filter by fish type if provided
    fish_type_filter = request.GET.get('fish_type')
    if fish_type_filter:
        catches = catches.filter(fish_type__icontains=fish_type_filter)

    # Filter by location if provided
    location_filter = request.GET.get('location')
    if location_filter:
        catches = catches.filter(location__icontains=location_filter)

    # Pagination
    paginator = Paginator(catches, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'fish_type_filter': fish_type_filter,
        'location_filter': location_filter,
        'title': 'Fish Marketplace - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/marketplace.html', context)


@login_required
def catch_detail(request, catch_id):
    """Display details of a specific catch for purchase"""
    catch = get_object_or_404(Catch, id=catch_id, status='unsold')

    # Get existing bids for this catch
    existing_bids = Bid.objects.filter(catch=catch, buyer=request.user, status='active')

    context = {
        'catch': catch,
        'existing_bids': existing_bids,
        'title': f'Purchase {catch.fish_type} - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/catch_detail.html', context)


@login_required
def purchase_catch(request, catch_id):
    """Purchase a catch directly"""
    catch = get_object_or_404(Catch, id=catch_id, status='unsold')

    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            purchase = form.save(commit=False)
            purchase.buyer = request.user
            purchase.catch = catch
            purchase.total_price = purchase.quantity * purchase.unit_price
            purchase.save()

            # Update catch status to sold
            catch.status = 'sold'
            catch.save()

            messages.success(request, 'Purchase completed successfully!')
            return redirect('fish_buyers:purchase_detail', purchase_id=purchase.id)
    else:
        form = PurchaseForm()

    context = {
        'form': form,
        'catch': catch,
        'title': f'Purchase {catch.fish_type} - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/purchase_form.html', context)


@login_required
def bid_on_catch(request, catch_id):
    """Place a bid on a catch"""
    catch = get_object_or_404(Catch, id=catch_id, status='unsold')

    if request.method == 'POST':
        form = BidForm(request.POST)
        if form.is_valid():
            bid = form.save(commit=False)
            bid.buyer = request.user
            bid.catch = catch
            bid.save()

            messages.success(request, 'Bid placed successfully!')
            return redirect('fish_buyers:catch_detail', catch_id=catch.id)
    else:
        form = BidForm()

    context = {
        'form': form,
        'catch': catch,
        'title': f'Bid on {catch.fish_type} - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/bid_form.html', context)


@login_required
def my_purchases(request):
    """Display current user's purchases"""
    purchases = Purchase.objects.filter(buyer=request.user).select_related('catch__fisher').order_by('-created_at')

    # Pagination
    paginator = Paginator(purchases, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'title': 'My Purchases - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/my_purchases.html', context)


@login_required
def purchase_detail(request, purchase_id):
    """Display details of a specific purchase"""
    purchase = get_object_or_404(Purchase, id=purchase_id, buyer=request.user)

    context = {
        'purchase': purchase,
        'title': f'Purchase #{purchase.id} - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/purchase_detail.html', context)


@login_required
def my_bids(request):
    """Display current user's bids"""
    bids = Bid.objects.filter(buyer=request.user).select_related('catch__fisher').order_by('-created_at')

    # Pagination
    paginator = Paginator(bids, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'title': 'My Bids - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/my_bids.html', context)


@login_required
def fish_requests(request):
    """Display all fish requests"""
    requests = FishRequest.objects.filter(status='open').select_related('requester').order_by('-created_at')

    # Pagination
    paginator = Paginator(requests, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'title': 'Fish Requests - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/fish_requests.html', context)


@login_required
def create_fish_request(request):
    """Create a new fish request"""
    if request.method == 'POST':
        form = FishRequestForm(request.POST)
        if form.is_valid():
            fish_request = form.save(commit=False)
            fish_request.requester = request.user
            fish_request.save()

            messages.success(request, 'Fish request created successfully!')
            return redirect('fish_buyers:fish_requests')
    else:
        form = FishRequestForm()

    context = {
        'form': form,
        'title': 'Create Fish Request - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/fish_request_form.html', context)


@login_required
def my_fish_requests(request):
    """Display current user's fish requests"""
    requests = FishRequest.objects.filter(requester=request.user).order_by('-created_at')

    # Pagination
    paginator = Paginator(requests, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'title': 'My Fish Requests - Sustainable Fishing'
    }
    return render(request, 'fish_buyers/my_fish_requests.html', context)


@login_required
def buyer_dashboard(request):
    """Dashboard for buyers"""
    user = request.user

    # Get user's stats
    total_purchases = Purchase.objects.filter(buyer=user).count()
    active_bids = Bid.objects.filter(buyer=user, status='active').count()
    open_requests = FishRequest.objects.filter(requester=user, status='open').count()

    # Get recent purchases
    recent_purchases = Purchase.objects.filter(buyer=user).select_related('catch__fisher').order_by('-created_at')[:5]

    # Get recent bids
    recent_bids = Bid.objects.filter(buyer=user).select_related('catch__fisher').order_by('-created_at')[:5]

    context = {
        'user': user,
        'total_purchases': total_purchases,
        'active_bids': active_bids,
        'open_requests': open_requests,
        'recent_purchases': recent_purchases,
        'recent_bids': recent_bids,
        'title': f'Buyer Dashboard - {user.full_name or user.username}'
    }
    return render(request, 'fish_buyers/dashboard.html', context)
