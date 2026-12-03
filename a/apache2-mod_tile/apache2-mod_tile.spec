%define _unpackaged_files_terminate_build 1
%define _localstatedir %_var
%define _runtimedir /run

%def_without check
%def_with doc

%define modname tile

Name: apache2-mod_%modname
Version: 0.9.1
Release: alt1

Summary: A system to serve raster tiles
License: GPL-2.0-only
Group: System/Servers
URL: https://wiki.openstreetmap.org/wiki/Mod_tile
VCS: https://github.com/openstreetmap/mod_tile

Source: %name-%version.tar
Patch: %name-%version-%release.patch

Requires: %apache2_name-base > 2.2.22-alt15
Requires: %apache2_name-mmn = %apache2_mmn
Requires: %apache2_libapr_name >= %apache2_libapr_evr
Requires: %apache2_libaprutil_name >= %apache2_libaprutil_evr

BuildRequires(pre): apache2-devel > 2.2.22-alt15
BuildRequires(pre): rpm-macros-systemd
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: libicu-devel
BuildRequires: glib2-devel
BuildRequires: libiniparser-devel
BuildRequires: libmapnik-devel
BuildRequires: libcurl-devel
BuildRequires: libcairo-devel
BuildRequires: libmemcached-devel
%ifnarch %ix86
BuildRequires: librados-devel
%endif
%if_with check
BuildRequires: ctest
BuildRequires: curl
BuildRequires: jq
BuildRequires: mapnik-plugins
BuildRequires: /proc
%endif
%if_with doc
BuildRequires: doxygen
%endif

%description
mod_tile is a system to serve raster tiles for example to use within
a slippy map.  It provides a dynamic combination of efficient caching
and on the fly rendering.  Due to its dynamic rendering, only a small
fraction of overall tiles need to be kept on disk, reducing the resources
required.  At the same time, its caching strategy allows for a high
performance serving and can support several thousand requests per second.

%package -n renderd
Summary: A daemon that renders map tiles using mapnik
Group: Engineering
Requires: %name = %EVR
Requires: mapnik-plugins

%description -n renderd
%summary.

%if_with doc
%package doc
Summary: Documentation files for %name
Group: Documentation
BuildArch: noarch

%description doc
%summary.

%endif

%prep
%setup
%autopatch -p1

%build
%cmake \
    -DCMAKE_INSTALL_LOCALSTATEDIR=%_localstatedir \
    -DCMAKE_INSTALL_RUNSTATEDIR=%_runtimedir \
    -DCMAKE_INSTALL_SYSCONFDIR=%_sysconfdir \
    -DENABLE_TESTS=%{?_with_check:ON}%{!?_with_check:OFF} \
    -DENABLE_DOXYGEN=%{?_with_doc:ON}%{!?_with_doc:OFF}
%cmake_build

%install
%cmake_install

# for %%ghost
mkdir -p %buildroot%apache2_mods_enabled
touch %buildroot%apache2_mods_enabled/%modname.load

# based on upstream/systemd branch and packaging for Arch and Debian
install -d %buildroot%_sysusersdir
cat > %buildroot%_sysusersdir/renderd.conf <<__EOF__
u!	renderd	-	"renderd user"
__EOF__

install -d %buildroot%_tmpfilesdir
cat > %buildroot%_tmpfilesdir/renderd.conf <<__EOF__
d	%_runtimedir/renderd	0755	renderd	renderd	-
d	%_cachedir/renderd	0755	renderd	renderd
d	%_cachedir/renderd/tiles	0755	renderd	renderd
__EOF__

install -d %buildroot%_unitdir
cat > %buildroot%_unitdir/renderd.service <<__EOF__
[Unit]
Description=Daemon that renders map tiles using mapnik
Documentation=man:renderd
After=network.target auditd.service

[Service]
RuntimeDirectory=%_runtimedir/renderd
RuntimeDirectoryMode=0755
ExecStart=%_bindir/renderd -f

[Install]
WantedBy=multi-user.target
__EOF__

%check
%ctest -E renderd_num_threads_.*

%files
%doc AUTHORS COPYING README.md screenshot.jpg
%apache2_moduledir/mod_%modname.so
%config(noreplace) %apache2_mods_available/%modname.load
%ghost %apache2_mods_enabled/%modname.load

%files -n renderd
%_bindir/renderd
%_bindir/render_expired
%_bindir/render_list
%_bindir/render_old
%_bindir/render_speedtest
%_sysconfdir/renderd.conf
%_unitdir/renderd.service
%_sysusersdir/renderd.conf
%_tmpfilesdir/renderd.conf
%_man1dir/*.1.*
%_man5dir/*.5.*

%files doc
%doc %_cmake__builddir/docs/html/*

%changelog
* Thu Dec 03 2026 Valery Zabrovsky <brow@altlinux.org> 0.9.1-alt1
- New version 0.9.1.
- Switch to CMake build (autotools are deprecated upstream).
- Disable checks for now (not supported by the server sandbox).
- Improve sysusers and tmpfiles.
- Add doc package.

* Fri Nov 06 2026 Daniel Zagaynov <kotopesutility@altlinux.org> 0.8.1-alt1.1
- NMU: fix FTBFS with autoconf 2.73

* Tue Sep 29 2026 Valery Zabrovsky <brow@altlinux.org> 0.8.1-alt1
- Initial build for ALT Sisyphus.
