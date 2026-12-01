%define fname jetbrains-mono-nerd

Name: fonts-ttf-%fname
Version: 3.5.1
Release: alt1

Summary: Nerd Fonts patched JetBrains Mono font family

License: OFL-1.1
Group: System/Fonts/True type
URL: https://github.com/ryanoasis/nerd-fonts
# Source-url: https://github.com/ryanoasis/nerd-fonts/releases/download/v%version/JetBrainsMono.tar.xz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-macros-fonts
BuildRequires: rpm-build-fonts

%description
JetBrains Mono is a monospaced font family for developers. This Nerd Fonts
edition adds programming and terminal icons. It includes the standard, Mono
and Propo variants, with and without coding ligatures.

%prep
%setup

%install
%ttf_fonts_install %fname

%files -f %fname.files
%doc OFL.txt README.md

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 3.5.1-alt1
- initial build for Sisyphus (closes: #53686)

