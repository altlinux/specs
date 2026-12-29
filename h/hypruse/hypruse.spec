%define _unpackaged_files_terminate_build 1

Name: hypruse
Version: 0.17.1
Release: alt1

Summary: MCP server enabling AI agents to control the Hyprland desktop natively
Group: Graphical desktop/Other
License: MIT
Url: https://github.com/IlyasKhallouki/hypruse
VCS: https://github.com/IlyasKhallouki/hypruse

ExcludeArch: %ix86

Requires: hyprland
Requires: grim
Requires: wtype
Requires: ImageMagick-tools
Requires: wl-clipboard

# Source-url: https://github.com/IlyasKhallouki/%name/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %pyproject_deps_config_name

Requires: python3-module-%name = %EVR

BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build

%description
Computer use for Hyprland - MCP server giving AI agents native hands
on your Wayland desktop. No ydotool, no root, no portals.

%package -n python3-module-%name
Summary: %summary
Group: Development/Python
%pyproject_runtimedeps_metadata
AutoReq: yes, nopython3
BuildArch: noarch

%description -n python3-module-%name
%summary

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%files
%files -n python3-module-%name
%doc README.md
%_bindir/%name
%python3_sitelibdir_noarch/%name
%python3_sitelibdir_noarch/%{pyproject_distinfo %name}

%changelog
* Tue Dec 29 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.17.1-alt1
- new version

* Mon Dec 21 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.17.0-alt1
- new version

* Wed Dec 09 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.16.1-alt1
- initial build for ALT Linux
