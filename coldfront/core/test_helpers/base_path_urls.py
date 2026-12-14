# SPDX-FileCopyrightText: (C) ColdFront Authors
#
# SPDX-License-Identifier: AGPL-3.0-or-later

from django.urls import include, path

urlpatterns = [
    path("coldfront/", include("coldfront.config.urls")),
]
