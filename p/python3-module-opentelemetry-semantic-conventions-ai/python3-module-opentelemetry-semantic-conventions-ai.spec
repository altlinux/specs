%define _unpackaged_files_terminate_build 1
%define pypi_name opentelemetry-semantic-conventions-ai
Name: python3-module-opentelemetry-semantic-conventions-ai
Version: 0.5.1
Release: alt1
Summary: OpenTelemetry Semantic Conventions Extension for Large Language Models
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/opentelemetry-semantic-conventions-ai/
Vcs: https://github.com/traceloop/openllmetry

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

%description
OpenTelemetry Semantic Conventions Extension for Large Language Models.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%python3_sitelibdir/opentelemetry/semconv_ai/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 0.5.1-alt1
- updated from 0.4.1 to 0.5.1

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.4.1-alt1
- Initial build for Sisyphus.
