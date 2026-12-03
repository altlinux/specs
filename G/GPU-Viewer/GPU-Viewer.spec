%define _unpackaged_files_terminate_build 1

Name:    GPU-Viewer
Version: 4.10
Release: alt1

Summary: A front-end to glxinfo, vulkaninfo, clinfo and es2_info - Linux
License: GPL-3.0
Group:   Monitoring
URL:     https://github.com/arunsivaramanneo/GPU-Viewer

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: gcc-c++ meson rpm-build-python3
Requires: icon-theme-hicolor
Requires: typelib(Adw)
Requires: lsb-release
Requires: clinfo
Requires: vdpauinfo

BuildArch: noarch

%add_python3_req_skip Common Filenames OpenCL OpenGLViewer VdpauViewer
%add_python3_req_skip VulkanVideoViewer aboutPage const vulkan_viewer
%add_python3_req_skip FrameBuffer SummaryViewer GpuZViewer

%description
This project aims to capture all the important details of glxinfo, vulkaninfo
and clinfo in a GUI. The project is being developed using python 3 pygobject
with GTK4. All the important details are extracted using glxinfo/vulkaninfo/clinfo
with the combination of grep, CAT , AWK commands and displayed in the front-end.
There is no hard OpenGL Programming involved, until glxinfo, vulkaninfo and
clinfo works the GPU-viewer will also work.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
%doc LICENSE README.md
%_bindir/gpu-viewer
%_datadir/gpu-viewer/
%_datadir/metainfo/io.github.arunsivaramanneo.GPUViewer.metainfo.xml
%_desktopdir/io.github.arunsivaramanneo.GPUViewer.desktop
%_iconsdir/hicolor/*/apps/io.github.arunsivaramanneo.GPUViewer.png

%changelog
* Thu Dec 03 2026 Sergey Palcheh <minergenon@altlinux.org> 4.10-alt1
- new version 4.10

* Wed Nov 04 2026 Sergey Palcheh <minergenon@altlinux.org> 4.05-alt1
- new version 4.05

* Sat Oct 31 2026 Sergey Palcheh <minergenon@altlinux.org> 4.04-alt1
- new version 4.04

* Mon Sep 14 2026 Sergey Palcheh <minergenon@altlinux.org> 4.02-alt1
- new version 4.02

* Fri Sep 04 2026 Sergey Palcheh <minergenon@altlinux.org> 4.00-alt1
- new version 4.00

* Wed Jun 17 2026 Sergey Palcheh <minergenon@altlinux.org> 3.35-alt1
- new version (3.35)
- removed obsolete fix-opencl-unboundlocalerror.patch (OpenCL.py rewritten in 3.35)

* Tue May 26 2026 Sergey Palcheh <minergenon@altlinux.org> 3.32-alt1
- new version (3.32)
- added patch fix-opencl-unboundlocalerror.patch

* Sun Jun 01 2025 Sergey Palcheh <minergenon@altlinux.org> 3.12-alt1
- new version (3.12) with rpmgs script

* Wed Feb 26 2025 Sergey Palcheh <minergenon@altlinux.org> 3.10-alt1
- Initial build for Sisyphus
