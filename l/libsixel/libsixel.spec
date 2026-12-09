%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%define soname 1
%ifnarch %ix86
%set_verify_elf_method strict
%endif

Name: libsixel
Version: 1.8.7
Release: alt1.r2
Epoch: 1

Summary: A SIXEL encoder/decoder implementation
License: MIT
Group: System/Libraries
URL: https://github.com/libsixel/libsixel

Source0: %name-%version.tar

# Automatically added by buildreq on Fri Nov 23 2018 (-bb)
BuildRequires: libcurl-devel libgd3-devel libgdk-pixbuf-devel libjpeg-devel libnss-myhostname libpng-devel
BuildRequires: libstb-devel >= 2.38-alt7.g40adb99.20241008 python3-devel

%description
This package provides encoder/decoder implementation for DEC SIXEL graphics,
and some converter programs.

%package -n %{name}%{soname}
Summary: %summary
Group: System/Libraries
Provides: %name = %EVR

%description -n %{name}%{soname}
%summary

%package -n sixel-utils
Summary: %summary
Group: Graphics

%description -n sixel-utils
%summary

%package devel
Summary: %summary
Group: Development/C

%package -n python3-module-%name
Summary: Python3 bindings for %name
Group: Development/Python3
Requires: %{name}%{soname} = %EVR
BuildArch: noarch

%description devel
%summary

%package -n zsh-completion-%name
Summary: Zsh completion for %name
Group: Shells
BuildArch: noarch
Requires: %{name}%{soname} = %EVR

%description -n zsh-completion-%name
Zsh completion for %name.

%package -n bash-completion-%name
Summary: Bash completion for %name
Group: Shells
BuildArch: noarch
Requires: bash-completion
Requires: %{name}%{soname} = %EVR

%description -n bash-completion-%name
Bash completion for %name.

%description -n python3-module-%name
Python3 bindings for %name

%prep
%setup -q
# Unbundle stb_image, stb_image_write:
pushd src
ln -svf %_includedir/stb/stb_image.h %_includedir/stb/stb_image_write.h ./
popd


%build
%autoreconf
%configure \
  --with-gdk-pixbuf2 \
  --with-curl
%make_build

%install
%makeinstall_std
rm -fv %buildroot%_libdir/*.a ||:

%files -n sixel-utils
%_bindir/img2sixel
%_bindir/sixel2png
%_man1dir/*
%_man5dir/*

%files -n %{name}%{soname}
%_libdir/%name.so.*

%files devel
%_libdir/%name.so
%_pkgconfigdir/%name.pc
%_includedir/sixel.h
%_bindir/%name-config

%files -n python3-module-%name
%python3_sitelibdir_noarch/%name

%files -n zsh-completion-%name
%_datadir/zsh/site-functions/*

%files -n bash-completion-%name
%_datadir/bash-completion/completions/*

%changelog
* Wed Dec 09 2026 L.A. Kostis <lakostis@altlinux.ru> 1:1.8.7-alt1.r2
- Switch back to original version.
- Enable python3 bindings.
- Security fixes:
  + GHSA-hx93-w8p2-ffh5
  + GHSA-9jm7-77gr-qghv
  + GHSA-wpx3-h5g8-qr3w
  + CVE-2026-33023 (GHSA-hr25-g2j6-qjw6)
  + CVE-2026-33018 (GHSA-w46f-jr9f-rgvp)
  + CVE-2026-33019 (GHSA-c854-ffg9-g72c)
  + CVE-2026-33020 (GHSA-2xgm-4x47-2x2p)
  + CVE-2026-33021 (GHSA-j6m5-2cc7-3whc)

* Thu Nov 20 2025 L.A. Kostis <lakostis@altlinux.ru> 1.10.5-alt2
- Security fix for CVE-2025-9300.

* Mon Jan 20 2025 L.A. Kostis <lakostis@altlinux.ru> 1.10.5-alt1
- 1.10.5.
- Enforce stb requires due CVEs.

* Fri Dec 15 2023 L.A. Kostis <lakostis@altlinux.ru> 1.10.3-alt2
- Unbundle stb_image.

* Thu Mar 30 2023 L.A. Kostis <lakostis@altlinux.ru> 1.10.3-alt1
- 1.10.3.
- switch to meson.
- Security fixes for CVE-2020-11721, CVE-2020-19668.

* Thu Oct 21 2021 Grigory Ustinov <grenka@altlinux.org> 1.8.5-alt2
- fixed FTBFS.

* Wed Sep 30 2020 Fr. Br. George <george@altlinux.ru> 1.8.5-alt1
- update to 1.8.5

* Mon Nov 26 2018 Denis Smirnov <mithraen@altlinux.ru> 1.8.2-alt2
- remove static library

* Fri Nov 23 2018 Denis Smirnov <mithraen@altlinux.ru> 1.8.2-alt1
- first build for Sisyphus
