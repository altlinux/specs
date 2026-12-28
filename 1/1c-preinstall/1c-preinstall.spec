%define tested_version 8.5.1.1302
%define ftrigger 1c.filetrigger

Name:    1c-preinstall
Version: 8.5
Release: alt3

Summary: Set correct environment for 1C:Enterprise platform
License: GPL-2.0
Group:   System/Libraries
URL:     https://1c.ru/
Packager: Pavel Isopenko <pauli@altlinux.org>

BuildArch: noarch
Source: %name-%version.tar

Requires: at-spi2-atk
Requires: bzlib
Requires: glib2
Requires: glibc-core
Requires: glibc-pthread
Requires: libatk
Requires: libat-spi2-core
Requires: libavahi
Requires: libavif
Requires: libblkid
Requires: libbrotlicommon
Requires: libbrotlidec
Requires: libcairo
Requires: libcairo-gobject
Requires: libcom_err
Requires: libcups
Requires: libdbus
Requires: libdrm
Requires: libEGL
Requires: libepoxy
Requires: libexpat
Requires: libffi8
Requires: libfontconfig1
Requires: libfreetype
Requires: libfribidi
Requires: libgcc1
Requires: libgcrypt20
Requires: libgdk-pixbuf
Requires: libgio
Requires: libGL
Requires: libGLU
Requires: libglvnd
Requires: libGLX
Requires: libgraphite2
Requires: libgst-plugins1.0
Requires: libgstreamer1.0
Requires: libgtk+3
Requires: libharfbuzz
Requires: libharfbuzz-icu
Requires: libICE
Requires: libidn2
Requires: libkeyutils
Requires: libkrb5
Requires: liblzma
Requires: libmount
Requires: liborc
Requires: libpango
Requires: libpcre3
Requires: libpixman
Requires: libpng16
Requires: libpsl
Requires: libselinux
Requires: libSM
Requires: libsoup
Requires: libsqlite3
Requires: libsystemd
Requires: libthai0
Requires: libunistring2
Requires: libuuid
Requires: libwayland-client
Requires: libwayland-cursor
Requires: libwayland-egl
Requires: libwebkit2gtk
Requires: libwxGTK3.2-gl
Requires: libX11
Requires: libXau
Requires: libxcb
Requires: libXcomposite
Requires: libXcursor
Requires: libXdamage
Requires: libXdmcp
Requires: libXext
Requires: libXfixes
Requires: libXi
Requires: libXinerama
Requires: libxkbcommon
Requires: libxml2
Requires: libXrandr
Requires: libXrender
Requires: libXt
Requires: libXxf86vm
Requires: libzstd
Requires: zlib

Requires: libstdc++6

%description
This metapackage is intend to deploy correct environment for 1C:Enterprise platform installation.

This package also install Microsoft (tm) fonts are needed by 1C:Enterprise.

Tested with 1C:Enterprise platform version %tested_version

%description -l ru_RU.UTF-8
Метапакет предназначен для развёртывания корректного окружения перед установкой платформы 1С:Предприятия.

Также устанавливает шрифты Microsoft (tm), необходимые для отдельных конфигураций.

Проверено с версией платформы 1С:Предприятие %tested_version

%prep
%setup

%install
install -Dpm 0755 %ftrigger %buildroot%_rpmlibdir/%ftrigger

%files
%_rpmlibdir/%ftrigger

%changelog
* Mon Dec 28 2026 Anton Farygin <rider@altlinux.org> 8.5-alt3
- NMU: libffi7 -> libffi8

* Fri Nov 20 2026 Aleksandr Shamaraev <shad@altlinux.org> 8.5-alt2
- NMU: libthai -> libthai0

* Mon Jul 27 2026 Pavel Isopenko <pauli@altlinux.org> 8.5-alt1
- new version 8.5
- plus libwebkit2gtk
- minus libgpg-error

* Tue Oct 21 2025 Pavel Isopenko <pauli@altlinux.org> 8.3-alt25
- minus libdatrie

* Tue Jul 29 2025 Pavel Isopenko <pauli@altlinux.org> 8.3-alt24
- requires libwxGTK3.2-gl instead of libwxGTK3.0-gl
- plus libavif, libdrm, libEGL,libGLU

* Mon Jun 02 2025 Andrey Cherepanov <cas@altlinux.org> 8.3-alt23
- requires libwxGTK3.0-gl (ALT #54585)

* Thu Jan 16 2025 Sergey V Turchin <zerg@altlinux.org> 8.3-alt22
- remove proptietary requires because distros incompatiblity (closes: 52065)

* Mon Jan 13 2025 Pavel Isopenko <pauli@altlinux.org> 8.3-alt21
- minus libenchant

* Thu Nov 14 2024 Sergey V Turchin <zerg@altlinux.org> 8.3-alt20
- remove requires incompatible with p10 (libcrypto3 and libssl3)

* Tue Nov 12 2024 Sergey V Turchin <zerg@altlinux.org> 8.3-alt19
- remove ugly requires to xorg-96dpi (closes: 52026)

* Tue Nov 12 2024 Pavel Isopenko <pauli@altlinux.org> 8.3-alt18
- new 1c.filetrigger
- clarification of dependencies: plus libcrypto3 and libssl3

* Fri Oct 11 2024 Andrey Cherepanov <cas@altlinux.org> 8.3-alt17
- Required xorg-96dpi according https://t.me/alt_linux/448716.

* Tue May 28 2024 Pavel Isopenko <pauli@altlinux.org> 8.3-alt16
- clarification of dependencies: minus libcrypto1.1 and libssl1.1 (ALT #50479)


* Thu May 16 2024 Pavel Isopenko <pauli@altlinux.org> 8.3-alt15
- Return into Sisyphus

