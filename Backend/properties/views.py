from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg, Count, Exists, OuterRef
from django.http import JsonResponse


from .forms import PropertyForm, PropertyRatingForm
from .models import Property, PropertyImage, PropertyVideo, PropertyRating

from requests.models import PropertyRequest


@login_required
def add_property(request):

    if request.user.role != 'LANDLORD':
        messages.error(request, 'Only landlords can add properties.')
        return redirect('login')

    if request.method == 'POST':

        form = PropertyForm(request.POST)

        if form.is_valid():

            property = form.save(commit=False)
            property.landlord = request.user
            property.save()

            # Save multiple property photos
            images = request.FILES.getlist('images')

            for image in images:
                PropertyImage.objects.create(
                    property=property,
                    image=image
                )

            # Save property videos
            videos = request.FILES.getlist('videos')

            for video in videos:
                PropertyVideo.objects.create(
                    property=property,
                    video=video
                )

            messages.success(
                request,
                'Property and media uploaded successfully!'
            )

            return redirect('landlord_dashboard')

    else:
        form = PropertyForm()

    return render(request, 'properties/add_property.html', {
        'form': form
    })

@login_required
def edit_property(request, property_id):

    if request.user.role != 'LANDLORD':
        messages.error(
            request,
            'Only landlords can edit properties.'
        )
        return redirect('login')

    property = get_object_or_404(
        Property,
        id=property_id,
        landlord=request.user
    )

    if request.method == 'POST':

        form = PropertyForm(
            request.POST,
            instance=property
        )

        if form.is_valid():

            form.save()

            # Add new property photos
            images = request.FILES.getlist('images')

            for image in images:
                PropertyImage.objects.create(
                    property=property,
                    image=image
                )

            # Add new property videos
            videos = request.FILES.getlist('videos')

            for video in videos:
                PropertyVideo.objects.create(
                    property=property,
                    video=video
                )

            messages.success(
                request,
                'Property updated successfully!'
            )

            return redirect('landlord_dashboard')

    else:

        form = PropertyForm(
            instance=property
        )

    return render(
        request,
        'properties/edit_property.html',
        {
            'form': form,
            'property': property,
        }
    )
@login_required
def delete_property(request, property_id):

    if request.user.role != 'LANDLORD':
        messages.error(
            request,
            'Only landlords can delete properties.'
        )
        return redirect('login')

    property = get_object_or_404(
        Property,
        id=property_id,
        landlord=request.user
    )

    if request.method == 'POST':

        property.delete()

        messages.success(
            request,
            'Property deleted successfully!'
        )

        return redirect('landlord_dashboard')

    return render(
        request,
        'properties/delete_property.html',
        {
            'property': property
        }
    )

@login_required
def browse_properties(request):

    if request.user.role != 'STUDENT':
        messages.error(
            request,
            'Only students can browse properties.'
        )
        return redirect('login')

    accepted_viewing = PropertyRequest.objects.filter(
        student=request.user,
        property=OuterRef('pk'),
        request_type=PropertyRequest.RequestType.VIEWING,
        status=PropertyRequest.Status.ACCEPTED
    )

    student_rating = PropertyRating.objects.filter(
        student=request.user,
        property=OuterRef('pk')
    )

    properties = Property.objects.filter(
        is_available=True
    ).select_related(
        'landlord'
    ).prefetch_related(
        'images',
        'videos'
    ).annotate(
        average_rating=Avg('ratings__rating'),
        rating_count=Count('ratings'),
        has_accepted_viewing=Exists(accepted_viewing),
        student_rating_value=student_rating.values('rating')[:1]
    )

    # -------------------------
    # SEARCH AND FILTERS
    # -------------------------

    search = request.GET.get('search', '').strip()
    min_rent = request.GET.get('min_rent', '').strip()
    max_rent = request.GET.get('max_rent', '').strip()
    house_type = request.GET.get('house_type', '').strip()
    bedrooms = request.GET.get('bedrooms', '').strip()
    number_of_beds = request.GET.get(
        'number_of_beds',
        ''
    ).strip()

    if search:
        properties = properties.filter(
            location__icontains=search
        )

    if min_rent:
        try:
            properties = properties.filter(
                rent__gte=min_rent
            )
        except (ValueError, TypeError):
            pass

    if max_rent:
        try:
            properties = properties.filter(
                rent__lte=max_rent
            )
        except (ValueError, TypeError):
            pass

    if house_type:
        properties = properties.filter(
            house_type=house_type
        )

    if bedrooms:
        try:
            properties = properties.filter(
                bedrooms=bedrooms
            )
        except (ValueError, TypeError):
            pass

    if number_of_beds:
        try:
            properties = properties.filter(
                number_of_beds=number_of_beds
            )
        except (ValueError, TypeError):
            pass

    properties = properties.order_by(
        '-created_at'
    )

    return render(
        request,
        'properties/browse_properties.html',
        {
            'properties': properties,
            'search': search,
            'min_rent': min_rent,
            'max_rent': max_rent,
            'house_type': house_type,
            'bedrooms': bedrooms,
            'number_of_beds': number_of_beds,
            'house_types': Property.HouseType.choices,
        }
    )

@login_required
def property_detail(request, property_id):

    property = Property.objects.prefetch_related(
        'images',
        'videos'
    ).get(id=property_id)

    return render(
        request,
        'properties/property_detail.html',
        {
            'property': property
        }
    )
@login_required
def rate_property(request, property_id):

    if request.user.role != 'STUDENT':
        return JsonResponse({
            'success': False,
            'message': 'Only students can rate properties.'
        }, status=403)

    property = get_object_or_404(
        Property,
        id=property_id
    )

    accepted_viewing = PropertyRequest.objects.filter(
        student=request.user,
        property=property,
        request_type=PropertyRequest.RequestType.VIEWING,
        status=PropertyRequest.Status.ACCEPTED
    ).exists()

    if not accepted_viewing:
        return JsonResponse({
            'success': False,
            'message': 'You can only rate a property after your viewing request has been accepted.'
        }, status=403)

    rating_value = request.POST.get('rating')

    if rating_value not in ['1', '2', '3', '4', '5']:
        return JsonResponse({
            'success': False,
            'message': 'Invalid rating.'
        }, status=400)

    existing_rating = PropertyRating.objects.filter(
        student=request.user,
        property=property
    ).first()

    if existing_rating:

        existing_rating.rating = int(rating_value)
        existing_rating.save()

    else:

        PropertyRating.objects.create(
            student=request.user,
            property=property,
            rating=int(rating_value)
        )

    average_rating = PropertyRating.objects.filter(
        property=property
    ).aggregate(
        average=Avg('rating')
    )['average']

    rating_count = PropertyRating.objects.filter(
        property=property
    ).count()

    return JsonResponse({
        'success': True,
        'rating': int(rating_value),
        'average_rating': float(average_rating or 0),
        'rating_count': rating_count
    })

@login_required
def delete_property_image(request, image_id):

    if request.user.role != 'LANDLORD':
        return JsonResponse({
            'success': False,
            'message': 'Only landlords can delete property photos.'
        }, status=403)

    image = get_object_or_404(
        PropertyImage,
        id=image_id,
        property__landlord=request.user
    )

    if request.method == 'POST':

        image.delete()

        return JsonResponse({
            'success': True,
            'message': 'Photo deleted successfully.'
        })

    return JsonResponse({
        'success': False,
        'message': 'Invalid request.'
    }, status=400)


@login_required
def delete_property_video(request, video_id):

    if request.user.role != 'LANDLORD':
        return JsonResponse({
            'success': False,
            'message': 'Only landlords can delete property videos.'
        }, status=403)

    video = get_object_or_404(
        PropertyVideo,
        id=video_id,
        property__landlord=request.user
    )

    if request.method == 'POST':

        video.delete()

        return JsonResponse({
            'success': True,
            'message': 'Video deleted successfully.'
        })

    return JsonResponse({
        'success': False,
        'message': 'Invalid request.'
    }, status=400)