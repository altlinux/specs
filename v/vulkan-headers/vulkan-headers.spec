Name: vulkan-headers
Version: 1.4.369
Release: alt1
Summary: Khronos group Vulkan API SDK headers

Group: Development/C++
License: Apache-2.0
Url: https://github.com/KhronosGroup/Vulkan-Headers

Source: %name-%version.tar

Patch: %name-alt-fix-shebang.patch

BuildRequires(pre): cmake rpm-build-python3 ninja-build
BuildRequires: gcc-c++

BuildArch: noarch

%description
Development headers for Vulkan applications.

%package -n vulkan-registry
Summary: Vulkan API registry
Group: Development/C++
BuildArch: noarch
Requires: vulkan-filesystem

# filter out self-provided requires
%add_python3_req_skip spec_tools.util
%add_python3_req_skip spec_tools.conventions
%add_python3_req_skip reg
%add_python3_req_skip apiconventions

%description -n vulkan-registry
Vulkan SDK API registry files.

%prep
%setup
%patch -p1

%build
%cmake -G Ninja -Wno-dev
%cmake_build

%install
%cmake_install

%files
%_includedir/vulkan
%_includedir/vk_video
%dir %_datadir/cmake/VulkanHeaders
%_datadir/cmake/VulkanHeaders/*.cmake

%files -n vulkan-registry
%_datadir/vulkan/registry

%changelog
* Thu Dec 10 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.369-alt1
- 1.4.369.

* Thu Dec 10 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.363.0-alt1
- 1.4.363.0.

* Thu Sep 10 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.357.0-alt1
- 1.4.357.0.

* Thu May 21 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.350.0-alt1
- 1.4.350.0.

* Thu Feb 19 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.341.0-alt1
- 1.4.341.0.

* Fri Jan 23 2026 L.A. Kostis <lakostis@altlinux.ru> 1.4.335.0-alt1
- 1.4.335.0.

* Thu Oct 23 2025 L.A. Kostis <lakostis@altlinux.ru> 1.4.328.1-alt1
- 1.4.328.1.

* Tue Aug 12 2025 L.A. Kostis <lakostis@altlinux.ru> 1.4.321-alt1
- 1.4.321.

* Sun May 11 2025 L.A. Kostis <lakostis@altlinux.ru> 1.4.313-alt1
- 1.4.313.

* Wed Mar 12 2025 L.A. Kostis <lakostis@altlinux.ru> 1.4.309-alt1
- 1.4.309.

* Fri Feb 07 2025 L.A. Kostis <lakostis@altlinux.ru> 1.4.304-alt1
- 1.4.304.

* Wed Dec 11 2024 L.A. Kostis <lakostis@altlinux.ru> 1.3.296-alt1
- 1.3.296.

* Wed Aug 28 2024 L.A. Kostis <lakostis@altlinux.ru> 1.3.290-alt1
- 1.3.290.
- fix shebang requires parsing.
- filter out own provides from python3 req.

* Thu May 30 2024 L.A. Kostis <lakostis@altlinux.ru> 1.3.283-alt1
- 1.3.283.

* Thu Mar 07 2024 L.A. Kostis <lakostis@altlinux.ru> 1.3.277-alt1
- Split out headers and registry to ease build.
