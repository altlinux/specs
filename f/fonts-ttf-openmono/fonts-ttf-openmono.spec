%define _unpackaged_files_terminate_build 1

Name: fonts-ttf-openmono
Version: 1.002
Release: alt1

Summary: OpenMono, a monospace family for code and terminals
License: OFL-1.1
Group: System/Fonts/True type
Url: https://openmono.com/
Vcs: https://github.com/anomalyco/openmono

BuildArch: noarch

Source: %name-%version.tar

Requires(pre): fontconfig
BuildRequires(pre): rpm-build-fonts

%description
OpenMono is a monospace family for code and terminals. It has 90 styles:
9 weights, 5 widths, upright and italic. Code ligatures are on by default,
and each ligature keeps its cells, so columns line up.

OpenMono is built on Iosevka by Belleve Invis. Anomaly builds it with Punch,
a type editor for monospace fonts.

%package nerd
Summary: OpenMono Nerd
Group: System/Fonts/True type
%description nerd
OpenMono Nerd is OpenMono with the Nerd Fonts icons, for terminals.
Prompts, git tools, file lists and status bars draw with these icons.

%package kinky
Summary: OpenMono Kinky
Group: System/Fonts/True type
%description kinky
OpenMono Kinky is OpenMono, but kinky. Eleven letters get alternate shapes as
their default shapes. Everything else is the same: the cells, the ligatures and
the 90 styles. It has no cv01 to cv04, because those four letters are among
its defaults.

%prep
%setup

%install
cd fonts/OpenMono/ttf
%ttf_fonts_install openmono
cd ../../OpenMonoKinky/ttf
%ttf_fonts_install openmono-kinky
cd ../../OpenMonoNerd/ttf
%ttf_fonts_install openmono-nerd

%files -f fonts/OpenMono/ttf/openmono.files
%files kinky -f fonts/OpenMonoKinky/ttf/openmono-kinky.files
%files nerd -f fonts/OpenMonoNerd/ttf/openmono-nerd.files

%changelog
* Thu Dec 17 2026 Anton Zhukharev <ancieg@altlinux.org> 1.002-alt1
- Updated to 1.002.

* Wed Dec 02 2026 Anton Zhukharev <ancieg@altlinux.org> 1.001-alt1
- Packaged for ALT Sisyphus.
