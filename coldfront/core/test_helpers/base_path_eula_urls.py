# SPDX-FileCopyrightText: (C) ColdFront Authors
#
# SPDX-License-Identifier: AGPL-3.0-or-later

from django.urls import path

from coldfront.core.allocation import views as allocation_views
from coldfront.core.test_helpers.base_path_urls import urlpatterns as base_path_urlpatterns

urlpatterns = [
    path(
        "coldfront/allocation/<int:pk>/review-eula",
        allocation_views.AllocationEULAView.as_view(),
        name="allocation-review-eula",
    ),
    *base_path_urlpatterns,
]
