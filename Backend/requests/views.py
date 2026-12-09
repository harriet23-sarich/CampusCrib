from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from properties.models import Property

from .forms import PropertyRequestForm
from .models import PropertyRequest
from accounts.models import Notification


@login_required
def create_request(request, property_id):

    if request.user.role != 'STUDENT':
        messages.error(
            request,
            'Only students can request properties.'
        )
        return redirect('login')

    property = get_object_or_404(
        Property,
        id=property_id
    )

    if request.method == 'POST':

        form = PropertyRequestForm(request.POST)

        if form.is_valid():

            property_request = form.save(commit=False)

            property_request.student = request.user
            property_request.property = property

            property_request.save()

            Notification.objects.create(
                recipient=property.landlord,
                message=f"A new rental request has been submitted for {property.title}."
            )

            messages.success(
                request,
                'Your property request has been submitted successfully!'
            )

            return redirect(
                'property_detail',
                property_id=property.id
            )

    else:
        form = PropertyRequestForm()

    return render(
        request,
        'requests/create_request.html',
        {
            'form': form,
            'property': property
        }
    )
@login_required
def manage_request(request, request_id):

    if request.user.role != 'LANDLORD':
        messages.error(
            request,
            'Only landlords can manage property requests.'
        )
        return redirect('login')

    property_request = get_object_or_404(
        PropertyRequest,
        id=request_id,
        property__landlord=request.user
    )

    if request.method == 'POST':

        action = request.POST.get('action')

        if action == 'accept':

            property_request.status = (
                PropertyRequest.Status.ACCEPTED
            )

            property_request.save()

            messages.success(
                request,
                'Request accepted successfully!'
            )

        elif action == 'reject':

            property_request.status = (
                PropertyRequest.Status.REJECTED
            )

            property_request.save()

            messages.success(
                request,
                'Request rejected successfully!'
            )

        return redirect('landlord_dashboard')

    return render(
        request,
        'requests/manage_request.html',
        {
            'property_request': property_request
        }
    )
