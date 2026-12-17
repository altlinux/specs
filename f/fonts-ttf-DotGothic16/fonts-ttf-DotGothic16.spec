%define _unpackaged_files_terminate_build 1

%define fname DotGothic16

Name: fonts-ttf-%fname
Version: 1.101
Release: alt1

Summary: Pixel font based on old 16x16 Gothic bitmap fonts
Group: System/Fonts/True type
License: OFL-1.1
Url: https://fonts.google.com/specimen/DotGothic16
VCS: https://github.com/fontworks-fonts/DotGothic16

BuildArch: noarch

# Source-url: https://github.com/fontworks-fonts/DotGothic16/archive/refs/tags/Version%version.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-build-fonts

%description
Dotgothic 16 is based on the old 16x16 Gothic bitmap font that can best
recreate the feel of pixel fonts from old video games, cell phones and
computer screens on print. With its high readability, this font has
become more popular in recent years due to the growing popularity of
pixel art.

%prep
%setup

%build
%install
cd fonts/ttf
%ttf_fonts_install %fname

%files -f fonts/ttf/%fname.files
%doc README.md

%changelog
* Thu Dec 17 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 1.101-alt1
- initial build for ALT Linux
