%define pypi_name graphene-django
%define mod_name  graphene_django

%def_with check

Name:    python3-module-%pypi_name
Version: 3.2.3
Release: alt3

Summary: Build powerful, efficient, and flexible GraphQL APIs with seamless Django integration
License: MIT
Group:   Development/Python3
URL:     https://github.com/graphql-python/graphene-django

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%if_with check
BuildRequires: python3-module-django
BuildRequires: python3-module-graphql-relay
BuildRequires: python3-module-pytest-django
BuildRequires: python3-module-promise
BuildRequires: python3-module-graphene
BuildRequires: python3-module-text-unidecode
BuildRequires: python3-module-django-dbbackend-sqlite3
BuildRequires: python3-module-django-filter
BuildRequires: python3-module-djangorestframework
%endif

BuildArch: noarch

Source: %pypi_name-%version.tar
Patch0: support-django-6.patch
Patch1: graphene-django-graphql-core-3.3.patch

%description
Graphene-Django is an open-source library that provides seamless integration
between Django, a high-level Python web framework, and Graphene,
a library for building GraphQL APIs. The library allows developers to create
GraphQL APIs in Django quickly and efficiently while maintaining
a high level of performance.

%prep
%setup -n %pypi_name-%version
%autopatch -p1
rm setup.cfg

%build
%pyproject_build

%install
%pyproject_install

%check
export PYTHONPATH=$PWD
export DJANGO_SETTINGS_MODULE=examples.django_test_settings

skips="test_integer_field_filter_type or test_other_filter_types or test_generate_graphql_file_on_call_graphql_schema or test_schema_representation"
skips="$skips or test_django_objecttype_convert_choices_enum or test_django_objecttype_choices_custom_enum_name"
skips="$skips or test_reports_validation_errors or test_errors_when_missing_operation_name or test_handles_syntax_errors_caught_by_graphql or test_should_query_filter_node_limit or test_mutation_with_modelform_djangoforminputtype or test_typed_choice_value or test_select_related_and_prefetch_related_are_respected or test_get_queryset_called_on_field or test_get_queryset_called_on_foreignkey or test_should_query_node_filtering_with_distinct_queryset or test_should_query_nullable_one_to_one_relation_with_custom_resolver"

py.test-3 -k "not ($skips)"


%files
%doc *.md
%python3_sitelibdir/%mod_name/*.py
%python3_sitelibdir/%mod_name/__pycache__/
%python3_sitelibdir/%mod_name/filter/
%python3_sitelibdir/%mod_name/forms/
%python3_sitelibdir/%mod_name/management/
%python3_sitelibdir/%mod_name/rest_framework/
%python3_sitelibdir/%mod_name/static/
%python3_sitelibdir/%mod_name/templates/
%python3_sitelibdir/%mod_name/utils/
%python3_sitelibdir/%mod_name/debug/
%python3_sitelibdir/%mod_name/tests/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Fri Dec 11 2026 Anton Vyatkin <toni@altlinux.org> 3.2.3-alt3
- Fix FTBFS.

* Wed May 20 2026 Anton Vyatkin <toni@altlinux.org> 3.2.3-alt2
- Fix FTBFS.

* Thu Mar 13 2025 Anton Vyatkin <toni@altlinux.org> 3.2.3-alt1
- (NMU) New version 3.2.3.

* Thu Jun 13 2024 Anton Vyatkin <toni@altlinux.org> 3.2.2-alt1
- (NMU) New version 3.2.2.

* Mon Apr 15 2024 Anton Vyatkin <toni@altlinux.org> 3.2.1-alt1
- (NMU) New version 3.2.1.

* Tue Jan 09 2024 Alexander Burmatov <thatman@altlinux.org> 3.2.0-alt1
- New 3.2.0 version.

* Wed Oct 04 2023 Alexander Burmatov <thatman@altlinux.org> 3.1.5-alt1
- Initial build for Sisyphus.
