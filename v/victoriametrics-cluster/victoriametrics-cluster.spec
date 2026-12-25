%global import_path github.com/VictoriaMetrics/VictoriaMetrics

%global _unpackaged_files_terminate_build 1

%def_with system_libzstd

Name: victoriametrics-cluster
Version: 1.159.0
Release: alt1
Summary: The best long-term remote storage for Prometheus

Group: Development/Other
License: Apache-2.0
Url: https://victoriametrics.com/

Packager: Alexey Shabalin <shaba@altlinux.org>

Source0: %name-%version.tar

Source2: vminsert.service
Source3: vminsert.sysconfig
Source4: vmselect.service
Source5: vmselect.sysconfig
Source6: vmstorage.service
Source7: vmstorage.sysconfig

#ExclusiveArch:  %go_arches
ExclusiveArch: x86_64 aarch64 riscv64 loongarch64
BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.27.5
%if_with system_libzstd
BuildRequires: libzstd-devel-static
%endif

%description
VictoriaMetrics cluster consists of the following services:

- vmstorage - stores the data
- vminsert - proxies the ingested data to vmstorage shards using consistent hashing
- vmselect - performs incoming queries using the data from vmstorage

Each service may scale independently and may run on the most suitable hardware.
vmstorage nodes don't know about each other, don't communicate with each other and don't share any data.
This is shared nothing architecture.
It increases cluster availability, simplifies cluster maintenance and cluster scaling.

%package vmstorage
Summary: vmstorage for %name
Group: Development/Other
Provides: vmstorage = %EVR
Provides: victoriametrics-vmstorage = %EVR
Requires(pre): victoriametrics-common

%description vmstorage
vmstorage performs the following tasks:
- Accepts inserts from `vminsert` nodes and stores them to local storage.
- Performs select requests from `vmselect` nodes.

%package vminsert
Summary: vminsert for %name
Group: Development/Other
Provides: vminsert = %EVR
Provides: victoriametrics-vminsert = %EVR
Requires(pre): victoriametrics-common

%description vminsert
vminsert routes the ingested data to vmstorage.

%package vmselect
Summary: vmselect for %name
Group: Development/Other
Provides: vmselect = %EVR
Provides: victoriametrics-vmselect = %EVR
Requires(pre): victoriametrics-common

%description vmselect
vmselect performs the following tasks:
- Splits incoming selects to tasks for vmstorage nodes and issues these tasks
  to all the vmstorage nodes in the cluster.
- Merges responses from all the vmstorage nodes and returns a single response.

%prep
%setup -q

%if_with system_libzstd
# unvendor libzstd
pushd vendor/github.com/valyala/gozstd/
rm -vf libzstd_* *.h
cat <<EOF > libzstd.go
package gozstd

/*
#cgo LDFLAGS: /usr/lib64/libzstd.a
*/
import "C"
EOF
popd
%endif

%build
export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%golang_prepare

cd .gopath/src/%import_path

export VERSION=%version
#export COMMIT=%%commit
export BRANCH=altlinux
export BUILDINFO_TAG=v%version

%make \
	vminsert \
	vmselect \
	vmstorage

%install
install -m 0755 -d %buildroot%_bindir
#cp victoria-metrics-prod %buildroot%_bindir/victoria-metrics-prod
cd .gopath/src/%import_path
install -m 0755 bin/vminsert %buildroot%_bindir/vminsert
install -m 0755 bin/vmselect %buildroot%_bindir/vmselect
install -m 0755 bin/vmstorage %buildroot%_bindir/vmstorage

mkdir -p %buildroot%_sharedstatedir/victoria-metrics/cluster-data
mkdir -p %buildroot%_sysconfdir/sysconfig
mkdir -p %buildroot%_unitdir
install -m644 %SOURCE2 %buildroot%_unitdir/vminsert.service
install -m644 %SOURCE3 %buildroot%_sysconfdir/sysconfig/vminsert
install -m644 %SOURCE4 %buildroot%_unitdir/vmselect.service
install -m644 %SOURCE5 %buildroot%_sysconfdir/sysconfig/vmselect
install -m644 %SOURCE6 %buildroot%_unitdir/vmstorage.service
install -m644 %SOURCE7 %buildroot%_sysconfdir/sysconfig/vmstorage

%post vminsert
%post_service vminsert
%preun vminsert
%preun_service vminsert

%post vmselect
%post_service vmselect
%preun vmselect
%preun_service vmselect

%post vmstorage
%post_service vmstorage
%preun vmstorage
%preun_service vmstorage

%files vminsert
%_bindir/vminsert
%config(noreplace) %_sysconfdir/sysconfig/vminsert
%_unitdir/vminsert.service

%files vmselect
%_bindir/vmselect
%config(noreplace) %_sysconfdir/sysconfig/vmselect
%_unitdir/vmselect.service

%files vmstorage
%_bindir/vmstorage
%config(noreplace) %_sysconfdir/sysconfig/vmstorage
%_unitdir/vmstorage.service
%dir %attr(0755, _victoriametrics, _victoriametrics) %_sharedstatedir/victoria-metrics/cluster-data

%changelog
* Mon Dec 21 2026 Alexander Stepchenko <geochip@altlinux.org> 1.159.0-alt1
- 1.142.0 -> 1.159.0.
- Fixes:
  + CVE-2026-41680: Marked: OOM Denial of Service via Infinite Recursion in marked Tokenizer
  + CVE-2026-139998: React Router: Polynomial-time ReDoS in matchPath and matchRoutes trailing-slash handling

* Fri May 08 2026 Alexey Shabalin <shaba@altlinux.org> 1.142.0-alt1
- updated from 1.122.0 to 1.142.0

* Wed Aug 13 2025 Ivan A. Melnikov <iv@altlinux.org> 1.122.0-alt2
- Use libzstd from the repository instead of the vendored one
  (fixes FTBFS on loongarch64).
- Build on riscv64 and loongarch64.

* Mon Aug 11 2025 Alexey Shabalin <shaba@altlinux.org> 1.122.0-alt1
- New version 1.122.0.

* Fri Feb 14 2025 Alexey Shabalin <shaba@altlinux.org> 1.110.0-alt1
- New version 1.110.0.

* Mon Dec 23 2024 Alexey Shabalin <shaba@altlinux.org> 1.108.1-alt1
- New version 1.108.1.

* Mon Dec 16 2024 Alexey Shabalin <shaba@altlinux.org> 1.108.0-alt1
- New version 1.108.0.

* Mon Oct 28 2024 Alexey Shabalin <shaba@altlinux.org> 1.105.0-alt1
- New version 1.105.0.

* Mon Jul 08 2024 Alexey Shabalin <shaba@altlinux.org> 1.101.0-alt3
- Fixed systemd units (ALT#50772, ALT#50773).

* Tue May 28 2024 Alexey Shabalin <shaba@altlinux.org> 1.101.0-alt2
- Fixed use Environment in systemd unit (ALT#50398).

* Fri May 17 2024 Alexey Shabalin <shaba@altlinux.org> 1.101.0-alt1
- New version 1.101.0.

* Tue Feb 20 2024 Alexey Shabalin <shaba@altlinux.org> 1.97.1-alt1
- New version 1.97.1.

* Mon Dec 04 2023 Alexey Shabalin <shaba@altlinux.org> 1.95.1-alt1
- new version 1.95.1
- add systemd units and configs

* Fri Oct 06 2023 Alexey Shabalin <shaba@altlinux.org> 1.94.0-alt1
- new version 1.94.0

* Thu Jul 27 2023 Alexey Shabalin <shaba@altlinux.org> 1.91.2-alt1
- new version 1.91.2

* Wed Dec 14 2022 Alexey Shabalin <shaba@altlinux.org> 1.85.0-alt1
- new version 1.85.0

* Mon Apr 25 2022 Alexey Shabalin <shaba@altlinux.org> 1.76.1-alt1
- new version 1.76.1

* Sat Dec 11 2021 Alexey Shabalin <shaba@altlinux.org> 1.70.0-alt1
- new version 1.70.0

* Fri Jul 30 2021 Alexey Shabalin <shaba@altlinux.org> 1.63.0-alt1
- new version 1.63.0

* Mon Jul 12 2021 Alexey Shabalin <shaba@altlinux.org> 1.62.0-alt1
- new version 1.62.0

* Thu Jun 24 2021 Alexey Shabalin <shaba@altlinux.org> 1.61.1-alt1
- new version 1.61.1

* Sat Mar 06 2021 Alexey Shabalin <shaba@altlinux.org> 1.55.1-alt1
- Initial build.
