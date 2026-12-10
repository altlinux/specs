%global import_path github.com/nginx/nginx-prometheus-exporter
%global _unpackaged_files_terminate_build 1

Name: nginx-prometheus-exporter
Version: 1.5.3
Release: alt1

Summary: NGINX Prometheus Exporter for NGINX and NGINX Plus
License: Apache-2.0
Group: Development/Other
URL: https://github.com/nginx/nginx-prometheus-exporter
VCS: https://github.com/nginx/nginx-prometheus-exporter

Source0: %name-%version.tar
Source1: vendor.tar
Source2: %name.service

ExclusiveArch: %go_arches
BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: golang >= 1.25.0
BuildRequires: /proc

%description
NGINX Prometheus exporter makes it possible
to monitor NGINX or NGINX Plus using Prometheus.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOFLAGS="-mod=vendor"
export GOFLAGS="-ldflags=-X=github.com/prometheus/common/version.Version=%version"

%golang_prepare

%golang_build .

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

install -Dm644 %SOURCE2 %buildroot%_unitdir/%name.service

%pre
groupadd -r -f %name > /dev/null 2>&1 ||:
useradd -r -g %name -d %_localstatedir/%name -s /sbin/nologin -c "Nginx-exporter services" %name > /dev/null 2>&1 ||:
usermod -a -G proc %name ||:

%post
%post_service %name

%preun
%preun_service %name

%files
%doc LICENSE README.md
%_bindir/%name
%_unitdir/%name.service

%changelog
* Wed Dec 09 2026 Anton Meleshnikov <alton@altlinux.org> 1.5.3-alt1
- Initial build for Sisyphus.
