%define _unpackaged_files_terminate_build 1

%global import_path github.com/VictoriaMetrics/VictoriaTraces

%def_with system_libzstd

Name: victoriatraces
Version: 0.13.0
Release: alt1

Summary: Fast and easy to use database for traces, which can efficiently handle terabytes of trace spans
License: Apache-2.0
Group: Development/Other
Url: https://victoriametrics.com
Vcs: https://github.com/VictoriaMetrics/VictoriaTraces.git

ExclusiveArch: %go_arches

Source0: %name-%version.tar
Source1: %name.service
Source2: vtagent.service
Source3: %name.sysconfig
Source4: vtagent.sysconfig

Requires(pre): %name-common = %EVR
Provides: victoria-traces = %EVR

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.27.3
BuildRequires: libzstd-devel-static

%description
%summary.

%package common
Summary: Common files and dirs for %name
Group: Development/Other
BuildArch: noarch

%description common
%summary.

%package vtagent
Summary: Receives, buffers, and forwards OpenTelemetry traces
Group: Development/Other
Requires(pre): %name-common = %EVR
Provides: vtagent = %EVR

%description vtagent
vtagent is an agent for accepting trace spans from OTLP exporters
and remote write them to VictoriaTraces .

%prep
%setup

%if_with system_libzstd
# unvendor libzstd
pushd vendor/github.com/valyala/gozstd/
rm -vf libzstd_* *.h
cat <<EOF > libzstd.go
package gozstd

/*
#cgo LDFLAGS: %_libdir/libzstd.a
*/
import "C"
EOF
popd
%endif

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

export GOFLAGS="${GOFLAGS:+$GOFLAGS }-trimpath"

export DATEINFO_TAG=$(date -d "@$SOURCE_DATE_EPOCH" -u +'%%Y%%m%%d-%%H%%M%%S')
export BUILDINFO_TAG=v%version
export PKG_TAG=v%version

%make victoria-traces
%make vtagent

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

install -d %buildroot%_sharedstatedir/victoria-traces/{,data,vtagent-remotewrite-data}

install -pDm0755 bin/victoria-traces %buildroot%_bindir/victoria-traces
install -pDm0755 bin/vtagent %buildroot%_bindir/vtagent

install -pDm0644 %SOURCE1 %buildroot%_unitdir/%name.service
install -pDm0644 %SOURCE2 %buildroot%_unitdir/vtagent.service
install -pDm0644 %SOURCE3 %buildroot%_sysconfdir/sysconfig/%name
install -pDm0644 %SOURCE4 %buildroot%_sysconfdir/sysconfig/%name-vtagent

%pre common
groupadd -r -f _%name 2>/dev/null ||:
useradd -r -g _%name -c 'Victoria Traces Daemon' \
    -s /sbin/nologin -M -d %_sharedstatedir/victoria-traces _%name 2>/dev/null ||:

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%post vtagent
%post_systemd vtagent.service

%preun vtagent
%preun_systemd vtagent.service

%files
%_bindir/victoria-traces
%_unitdir/%name.service
%config(noreplace) %attr(0640, root, _%name) %_sysconfdir/sysconfig/%name
%dir %attr(0755, _%name, _%name) %_sharedstatedir/victoria-traces/data

%files common
%doc docs/victoriatraces/README.md
%doc docs/victoriatraces/quick-start.md
%doc docs/victoriatraces/querying
%doc docs/victoriatraces/data-ingestion
%dir %attr(0755, _%name, _%name) %_sharedstatedir/victoria-traces

%files vtagent
%_bindir/vtagent
%_unitdir/vtagent.service
%config(noreplace) %attr(0640, root, _%name) %_sysconfdir/sysconfig/%name-vtagent
%dir %attr(0755, _%name, _%name) %_sharedstatedir/victoria-traces/vtagent-remotewrite-data

%changelog
* Tue Dec 29 2026 Alexander Stepchenko <geochip@altlinux.org> 0.13.0-alt1
- Initial build.
