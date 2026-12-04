%global import_path github.com/ClusterLabs/ha_cluster_exporter
%global _unpackaged_files_terminate_build 1
%define shortname ha_cluster_exporter

Name: prometheus-ha_cluster_exporter
Version: 1.4.2
Release: alt1

Summary: Prometheus exporter for Pacemaker based Linux HA clusters
License: Apache-2.0
Group: Monitoring
URL: https://github.com/ClusterLabs/ha_cluster_exporter
VCS: https://github.com/ClusterLabs/ha_cluster_exporter

Source0: %name-%version.tar
Source1: vendor.tar

ExclusiveArch:  %go_arches
BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: golang >= 1.25.0
BuildRequires: /proc

%description
The exporter is a stateless HTTP endpoint. On each HTTP request,
it locally inspects the cluster status by parsing pre-existing
distributed data, provided by the tools of the various cluster components.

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

install -Dm644 %shortname.yaml %buildroot%_sysconfdir/%name/%name.yaml
install -Dm644 %shortname.sysconfig %buildroot%_sysconfdir/sysconfig/%name
install -Dm644 %shortname.service %buildroot%_unitdir/%name.service

%pre
groupadd -r -f %name > /dev/null 2>&1 ||:
useradd -r -g %name -d %_localstatedir/%name -s /sbin/nologin -c "HA_cluster_exporter services" %name > /dev/null 2>&1 ||:
usermod -a -G proc %name ||:

%post
%post_service %name

%preun
%preun_service %name

%files
%doc README.md LICENSE
%doc doc/*
%_bindir/%shortname
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/sysconfig/%name
%config(noreplace) %_sysconfdir/%name/*
%_unitdir/%name.service

%changelog
* Thu Dec 03 2026 Anton Meleshnikov <alton@altlinux.org> 1.4.2-alt1
- Initial build for Sisyphus.
