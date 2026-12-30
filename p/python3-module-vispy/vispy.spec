#Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%define modulename vispy
%def_with check

Name: python3-module-vispy
Version: 0.17.0
Release: alt2

Summary: Interactive visualization in Python 3
License: BSD-3-Clause
Group: Development/Python3

URL: https://vispy.org/
VCS: https://github.com/vispy/vispy

# Source-url: https://github.com/vispy/vispy/archive/refs/tags/v%version.tar.gz
Source: %modulename-%version.tar
# Skip any vispy/visuals/tests which need get test-data (images)
# is network (via vispy/testing/image_tester.py)
Source1: conftest.py

%py3_requires freetype

BuildRequires(pre): rpm-macros-python3
Buildrequires: rpm-build-python3
Buildrequires: python3-module-hatchling
Buildrequires: python3-module-hatch-vcs
Buildrequires: python3-module-hatch-cython
BuildRequires: python3-module-numpy
BuildRequires: libnumpy-py3-devel

%if_with check
BuildRequires: fontconfig
BuildRequires: python3-module-hsluv
BuildRequires: xrandr
BuildRequires: xdpyinfo
BuildRequires: python3-module-kiwisolver
BuildRequires: pytest3
BuildRequires: xvfb-run
BuildRequires: python3-module-sphinx-gallery
BuildRequires: python3-module-numpydoc
BuildRequires: python3-module-networkx
BuildRequires: python3-module-PyQt6
BuildRequires: python3-module-freetype
BuildRequires: python3-module-pillow
BuildRequires: python3-module-pyside6
BuildRequires: python3-module-pyopengl
BuildRequires: python3-module-scipy
%endif

# Nobody provides this module
%add_python3_req_skip vispy.util.geometry.triangulation

%description
Vispy is an interactive 2D/3D data visualization library. It leverages Graphics
Processing Units through the OpenGL library to display large datasets.

%prep
%setup -n %modulename-%version
cp %SOURCE1 .

%build
%pyproject_build

%install
%pyproject_install

%check
# Part tests need network access (specifically, to raw.githubusercontent.com)
# test_meshio - need req module meshio 
%pyproject_run -- xvfb-run -s "-screen 0 1920x1080x24" -- pytest -vra \
	--deselect=vispy/io/tests/test_image.py::test_read_write_image \
	--deselect=vispy/io/tests/test_io.py::test_wavefront \
	--deselect=vispy/scene/cameras/tests/test_perspective.py::test_perspective_render \
	--deselect=vispy/scene/cameras/tests/test_perspective.py::test_panzoom_center \
	--deselect=vispy/scene/cameras/tests/test_perspective.py::test_panzoom_gesture_zoom \
	--deselect=vispy/scene/cameras/tests/test_perspective.py::test_turntable_gesture_zoom \
	--deselect=vispy/scene/widgets/tests/test_colorbar.py::test_colorbar_widget \
	--deselect=vispy/util/tests/test_config.py::test_config \
	--deselect=vispy/visuals/tests/test_image.py::test_image_nan \
	--deselect=vispy/io/tests/test_io.py::test_meshio \


%files
%doc README.rst LICENSE.txt
%python3_sitelibdir/%modulename
%python3_sitelibdir/%modulename-%version.dist-info

%changelog
* Wed Dec 30 2026 Anton Midyukov <antohami@altlinux.org> 0.17.0-alt2
- Cleanup spec.

* Fri Nov 20 2026 Polina Poidenko <polipoki@altlinux.org> 0.17.0-alt1
- New version 0.17.0.
- Enable check tests.
- Build with hatchling.
- Remove CHANGELOG.md, CITATION.rst, CODE_OF_CONDUCT.md, CONTRIBUTING.md.
- Add LICENSE.txt.
- Add depend on python3-module-freetype.

* Thu Aug 17 2023 Daniel Zagaynov <kotopesutility@altlinux.org> 0.13.0-alt1.1
- NMU: ignored unmet dependency

* Mon Jun 12 2023 Anton Midyukov <antohami@altlinux.org> 0.13.0-alt1
- new version (0.13.0) with rpmgs script

* Sun Aug 14 2022 Anton Midyukov <antohami@altlinux.org> 0.6.6-alt2
- Migration to PEP517
- Update Source-url

* Fri Jul 30 2021 Anton Midyukov <antohami@altlinux.org> 0.6.6-alt1
- initial build
