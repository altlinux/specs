Name: kvrocks
Version: 2.17.0
Release: alt1
Summary: Redis-compatible database using RocksDB storage

License: Apache-2.0
Group: Databases
Url: https://github.com/apache/kvrocks
# Source-url: https://github.com/apache/kvrocks/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: kvrocks.service
Source2: kvrocks@.service
Source3: kvrocks.sysusers.conf
Patch: kvrocks-system-libraries.patch
Patch1: kvrocks-config-include.patch
Patch2: kvrocks-query-return.patch
Patch3: kvrocks-system-lua-modules.patch
Patch4: kvrocks-notify-after-start.patch
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-cmake rpm-macros-systemd
BuildRequires: rpm-build-cmake gcc-c++ git
BuildRequires: libjsoncons-devel libspan-lite-devel libhat-trie-devel libpegtl3-devel
BuildRequires: libfast_float-devel librange-v3-devel libcpptrace-devel
BuildRequires: pkgconfig(rocksdb) pkgconfig(jemalloc) pkgconfig(libevent)
BuildRequires: pkgconfig(fmt) pkgconfig(spdlog) pkgconfig(libxxhash)
BuildRequires: pkgconfig(lua5.1-cjson) pkgconfig(lua5.1-struct) pkgconfig(lua5.1-cmsgpack)
BuildRequires: pkgconfig(luajit) pkgconfig(tbb) pkgconfig(snappy)
BuildRequires: pkgconfig(liblz4) pkgconfig(libzstd) pkgconfig(zlib) pkgconfig(openssl)

%description
Apache Kvrocks is a Redis-compatible key-value database with RocksDB storage.

%prep
%setup
%patch -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DENABLE_STATIC_LIBSTDCXX=OFF \
    -DENABLE_OPENSSL=ON -DFETCHCONTENT_FULLY_DISCONNECTED=ON
%cmake_build --target kvrocks kvrocks2redis

%install
install -Dm755 %_cmake__builddir/kvrocks %buildroot%_bindir/kvrocks
install -Dm755 %_cmake__builddir/kvrocks2redis %buildroot%_bindir/kvrocks2redis
install -Dm644 kvrocks.conf %buildroot%_sysconfdir/kvrocks/kvrocks.conf
sed -i -e 's|^dir .*|dir /var/lib/kvrocks|' \
    -e 's|^bind .*|bind 127.0.0.1|' \
    -e 's|^daemonize .*|daemonize no|' \
    -e 's|^supervised .*|supervised systemd|' \
    %buildroot%_sysconfdir/kvrocks/kvrocks.conf
install -Dm644 %SOURCE1 %buildroot%_unitdir/kvrocks.service
install -Dm644 %SOURCE2 %buildroot%_unitdir/kvrocks@.service
install -Dm644 %SOURCE3 %buildroot%_sysusersdir/kvrocks.conf
mkdir -p %buildroot/var/lib/kvrocks

%pre
%sysusers_create_package kvrocks %SOURCE3

%post
%post_systemd_postponed kvrocks

%preun
%preun_systemd kvrocks

%files
%doc LICENSE NOTICE README.md
%_bindir/kvrocks
%_bindir/kvrocks2redis
%dir %_sysconfdir/kvrocks
%config(noreplace) %_sysconfdir/kvrocks/kvrocks.conf
%_unitdir/kvrocks.service
%_unitdir/kvrocks@.service
%_sysusersdir/kvrocks.conf
%dir %attr(0750,_kvrocks,_kvrocks) /var/lib/kvrocks

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 2.17.0-alt1
- initial build for Sisyphus.
- ExcludeArch: %%ix86 (64-bit server only).

