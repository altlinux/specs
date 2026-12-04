%define gobuild go build -mod=vendor

%define sover 0
%define libname libhiddify-core

# cd hiddify-sing-box && go run -v ./cmd/internal/read_tag --nightly
%define singbox_ver 1.15.0-alpha.13

Name:    hiddify-core
Version: 5.9.15
Release: alt2

Summary: Multi-platform, open-source, secure and ad-free auto-proxy client
License: GPLv3
Group:   Networking/Other

URL:     https://hiddify.com/
VCS:     https://github.com/hiddify/hiddify-core

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar

Source2: %name-%version-hiddify-sing-box-replace-amneziawg-go.tar
Source3: %name-%version-hiddify-sing-box-replace-gvisor.tar
Source4: %name-%version-hiddify-sing-box-replace-MasterDnsVPN.tar
Source5: %name-%version-hiddify-sing-box-replace-psiphon-quic-go.tar
Source6: %name-%version-hiddify-sing-box-replace-psiphon-tls.tar
Source7: %name-%version-hiddify-sing-box-replace-sing-mux.tar
Source8: %name-%version-hiddify-sing-box-replace-sing-tun.tar
Source9: %name-%version-hiddify-sing-box-replace-sing.tar
Source10: %name-%version-hiddify-sing-box-replace-sing-vmess.tar
Source11: %name-%version-hiddify-sing-box-replace-soar.tar
Source12: %name-%version-hiddify-sing-box-replace-tailscale.tar
Source13: %name-%version-hiddify-sing-box-replace-wireguard-go.tar
Source14: %name-%version-hiddify-sing-box.tar
Source15: %name-%version-ray2sing.tar

Patch0: hiddify-core-5.9.15-upstream-bold-loong64.patch

ExclusiveArch: %go_arches

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: /proc

%package -n hiddify-cli
Summary: Multi-platform, open-source, secure and ad-free auto-proxy client
Group:   Networking/Other

%package -n %libname%sover
Summary: Multi-platform, open-source, secure and ad-free auto-proxy client
Group:   Networking/Other

%package -n %libname-devel
Summary: Multi-platform, open-source, secure and ad-free auto-proxy client
Group:   Networking/Other

%define desc\
A powerful, high-performance core for the Hiddify ecosystem, supporting all\
major protocols and platforms.

%description %desc

%description -n hiddify-cli %desc
This package provides command line utility.

%description -n %libname%sover %desc
This package provides %name shared library.

%description -n %libname-devel %desc
This package provides %name development files.

%prep
%setup -a1 -a2 -a3 -a4 -a5 -a6 -a7 -a8 -a9 -a10 -a11 -a12 -a13 -a14 -a15
%patch0 -p1 -d ./vendor/github.com/Psiphon-Labs/bolt

%build
export CGO_ENABLED=1

%gobuild \
	-tags="$(MAKEFLAGS= make -s NAIVE=0 print-TAGS)" \
	-buildmode=c-shared \
	-ldflags="\
		-X github.com/hiddify/hiddify-core/v2/hcommon/constants.Version=v%version\
		-X github.com/sagernet/sing-box/constant.Version=%singbox_ver \
		-checklinkname=0
		-extldflags -Wl,-soname,%libname.so.%sover" \
	-o="%libname.so.%sover" \
	./platform/desktop

CGO_LDFLAGS='-L. -l:%libname.so.%sover' \
%gobuild \
	-tags="$(MAKEFLAGS= make -s NAIVE=0 print-CLI_TAGS)" \
	-o=HiddifyCli \
	./cmd/bydll

%install
install -D ./%libname.so.%sover %buildroot%_libdir/%libname.so.%sover
install -D ./%libname.so.%sover %buildroot%_libdir/%libname.so
install -D ./%libname.so.h %buildroot%_includedir/hiddify-core.h
install -Dm755 ./HiddifyCli %buildroot%_bindir/HiddifyCli

%files -n hiddify-cli
%_bindir/HiddifyCli

%files -n %libname%sover
%_libdir/%libname.so.*

%files -n %libname-devel
%_libdir/%libname.so
%_includedir/hiddify-core.h

%changelog
* Fri Dec 04 2026 Ilya Sorochan <k0tran@altlinux.org> 5.9.15-alt2
- Add patch for bold dependency enabling loongarch64 support.

* Mon Nov 30 2026 Ilya Sorochan <k0tran@altlinux.org> 5.9.15-alt1
- Update version.

* Tue May 26 2026 Ilya Sorochan <k0tran@altlinux.org> 4.1.0-alt1
- Initial build.
