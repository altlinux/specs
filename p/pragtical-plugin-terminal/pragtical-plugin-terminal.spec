%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%set_verify_elf_method strict
%define oname terminal

Name: pragtical-plugin-terminal
Version: 2.0
Release: alt1
Summary: terminal practical plugin
License: MIT
Group: Development/Tools
Url: https://pragtical.dev/
Vcs: https://github.com/pragtical/terminal
Source: https://github.com/pragtical/terminal/archive/refs/tags/v2.0.tar.gz#/%name-%version.tar
# Pragtical version 3.16
Source1: pragtical_plugin_api.h
Source2: unidata.h
Patch0: %name-%version-alt.patch

Requires: pragtical

%description
`pragtical-terminal` is a (mostly) fully-featured terminal emulator designed to
slot into pragtical as a plugin for windows (Windows 10+ only), mac and linux.

%prep
%setup
%patch0 -p1
cp -a %SOURCE1 %SOURCE2 .

%build
gcc -shared %optflags %optflags_shared -o libterminal.so -I. -D_FILE_OFFSET_BITS=64 src/*.c

%install
mkdir -p %buildroot%_libdir/pragtical/plugins \
  %buildroot%_datadir/pragtical/plugins/terminal
install -pm644 -t %buildroot%_libdir/pragtical/plugins \
  libterminal.so
install -pm644 -t %buildroot%_datadir/pragtical/plugins/terminal \
  plugins/terminal/*
ln -sf ../../../../..%_libdir/pragtical/plugins/libterminal.so \
  %buildroot%_datadir/pragtical/plugins/terminal/

%files
%doc CHANGELOG* LICENSE* README*
%_libdir/pragtical/plugins/*
%_datadir/pragtical/plugins/terminal

%changelog
* Sat Dec 05 2026 Ildar Mulyukov <ildar@altlinux.ru> 2.0-alt1
- Initial build for Sisyphus
- header files are copied from Pragtical v3.16
