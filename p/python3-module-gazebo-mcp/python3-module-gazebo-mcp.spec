%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%def_with check

Name: python3-module-gazebo-mcp
Version: 0.2.0
Release: alt1

Summary: Gazebo simulation via the Model Context Protocol
License: MIT
Group: Development/Python
Url: https://github.com/sandraschi/gazebo-mcp
Vcs: https://github.com/sandraschi/gazebo-mcp
BuildArch: noarch

Source: %name-%version.tar
Source1: %pyproject_deps_config_name
Patch1: %name-%version-alt.patch

BuildRequires(pre): rpm-build-pyproject

# gz-sim is architecture-dependent, while this package is noarch.
# We can't explicitly require it because we'll get unmets on
# i586 and aarch64
#Requires: gz-sim
%pyproject_runtimedeps_metadata
%pyproject_builddeps_build
%if_with check
%pyproject_builddeps_metadata
%pyproject_builddeps_check
%endif

%description
MCP (Model Context Protocol) server for controlling Gazebo simulation.
Exposes tools for starting simulations, loading worlds, spawning and
managing models, and inspecting simulation state so that LLM agents
can drive a Gazebo instance.

%prep
%setup
%autopatch -p1
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
%if_with check
%pyproject_deps_resync_check_depgroup dev
%endif

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.md CHANGELOG.md LICENSE
%python3_sitelibdir_noarch/%pyproject_distinfo gazebo-mcp
%python3_sitelibdir_noarch/gazebo_mcp
%_bindir/gazebo-mcp

%changelog
* Tue Dec 22 2026 Pavel Petrykin <silverducks@altlinux.org> 0.2.0-alt1
- Initial build for Alt Linux.
