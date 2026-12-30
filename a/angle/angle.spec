Name: angle
Version: 7258
Release: alt1

Summary: ANGLE: OpenGL ES implementation on top of desktop OpenGL
License: BSD-3-Clause
Group: System/Libraries
URL: https://chromium.googlesource.com/angle/angle
VCS: https://chromium.googlesource.com/angle/angle

ExclusiveArch: aarch64 x86_64

Source: %name-%version.tar

Patch1: 001-fix-builder-error.patch
Patch2: 002-bsd-support.patch
Patch3: 003-metal-depth-upload-size.patch
Patch4: 004-ignore-image-height-in-2d-uploads.patch
Patch5: 005-metal-compressed-upload-pitch.patch

BuildRequires: cmake gcc-c++ ninja-build zlib-devel

%package -n libangle
Summary: Shared libraries of ANGLE, an OpenGL ES implementation
Group: System/Libraries

%package -n libangle-devel
Summary: Development files for ANGLE
Group: Development/C++
Requires: libangle = %version-%release

%description
ANGLE is a conformant implementation of OpenGL ES 2.0 and 3.0 on top of
desktop OpenGL, Direct3D, Metal and Vulkan. The browser engine Ladybird
uses it as its EGL/GLES driver in the compositor.

%description -n libangle
Shared libraries of ANGLE: libEGL_angle and libGLESv2_angle.

%description -n libangle-devel
Headers and pkg-config metadata for building applications against the
ANGLE libEGL and libGLESv2 implementations.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1

# The CMake build system and the generated source lists live in alt/ (they
# are not part of the upstream tree).
cp alt/CMakeLists.txt alt/Platform*.cmake alt/linux.cmake alt/DetectSSE2.cmake \
	alt/WebKit*.cmake alt/Compiler.cmake alt/GLESv2.cmake alt/D3D.cmake \
	alt/GL.cmake alt/Metal.cmake alt/angle.pc.in .

# The zlib wrapper helpers are the only pieces ANGLE takes from Chromium's
# zlib checkout; upstream ships them in third_party/zlib/google.
mkdir -p third_party/zlib/google
cp alt/compression_utils_portable.h alt/compression_utils_portable.cc \
	third_party/zlib/google/

# Generated version headers; the vcpkg port fills the templates with the
# pinned commit.
cat > angle_commit.h << 'EOF'
#define ANGLE_COMMIT_HASH "d9fc4a372074"
#define ANGLE_COMMIT_HASH_SIZE 12
#define ANGLE_COMMIT_DATE "invalid-date"
#define ANGLE_REVISION 7258
EOF
cp angle_commit.h src/common/angle_commit.h
cat > ANGLEShaderProgramVersion.h << 'EOF'
#define ANGLE_PROGRAM_VERSION "d9fc4a372074"
#define ANGLE_PROGRAM_VERSION_HASH_SIZE 12
EOF
cp ANGLEShaderProgramVersion.h src/common/ANGLEShaderProgramVersion.h

%build
%cmake \
	-DPORT=Linux \
	-DANGLE_IS_64_BIT_CPU=1 \
	-DVCPKG_TARGET_IS_WINDOWS=0 \
	-DUSE_METAL=OFF \
	-DBUILD_SHARED_LIBS=ON \
	-DANGLE_VERSION=%version
%cmake_build

%install
%cmake_install

%files -n libangle
%_libdir/libEGL_angle.so.*
%_libdir/libGLESv2_angle.so.*

%files -n libangle-devel
%doc LICENSE
%_includedir/angle
%_libdir/libEGL_angle.so
%_libdir/libGLESv2_angle.so
%_pkgconfigdir/angle.pc

%changelog
* Tue Dec 29 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 7258-alt1
- initial
