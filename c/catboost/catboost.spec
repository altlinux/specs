%define _unpackaged_files_terminate_build 1
%define abiversion 1

Name: catboost
Version: 1.2.10
Release: alt1

Summary: Gradient boosting library and command-line tools
License: Apache-2.0
Group: Sciences/Mathematics
URL: https://catboost.ai/
VCS: https://github.com/catboost/catboost.git

Source0: %name-%version.tar
Source1: java-reactor.xml
Patch0: 0001-Install-CatBoost-native-interfaces.patch
Patch1: 0002-Load-CatBoost-JNI-from-system.patch
Patch2: 0003-Link-with-system-OpenSSL.patch
Patch3: 0004-Run-JVM-applier-tests-with-JUnit-Platform.patch
Patch4: 0005-Respect-the-selected-ELF-linker.patch
Patch5: 0006-Rescan-CLAPACK-archives-with-GNU-ld.patch
Patch6: 0007-Fix-the-AArch64-longjmp-symbol-type.patch

# Upstream has no CMake build for 32-bit x86 Linux.
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-java
BuildRequires: cmake
BuildRequires: ctest
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: lld
BuildRequires: ninja-build
BuildRequires: libssl-devel
BuildRequires: ragel6
%ifarch x86_64
BuildRequires: yasm
%endif
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-jdk14)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-runner)
BuildRequires: mvn(org.apache.commons:commons-math3)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)

%description
CatBoost trains and applies gradient boosted decision tree models.

%package -n libcatboostmodel%abiversion
Summary: CatBoost model inference library
Group: System/Libraries

%description -n libcatboostmodel%abiversion
The public C interface for CatBoost model inference.

%package -n libcatboostmodel-devel
Summary: Development files for the CatBoost model inference library
Group: Development/C
Requires: libcatboostmodel%abiversion = %EVR

%description -n libcatboostmodel-devel
Headers and linker symlink for CatBoost model inference applications.

%package -n libcatboost%abiversion
Summary: CatBoost training library
Group: System/Libraries

%description -n libcatboost%abiversion
The public C interface for training CatBoost models.

%package -n libcatboost-devel
Summary: Development files for the CatBoost training library
Group: Development/C
Requires: libcatboost%abiversion = %EVR

%description -n libcatboost-devel
Headers and linker symlink for CatBoost training applications.

%package java-common
Summary: Common CatBoost Java classes
Group: Development/Java
BuildArch: noarch

%description java-common
Shared utilities for CatBoost Java modules.

%package java
Summary: CatBoost model inference library for Java
Group: Development/Java

%description java
Java interface for CatBoost model inference with its JNI library.

%package javadoc
Summary: CatBoost Java API documentation
Group: Development/Documentation
BuildArch: noarch

%description javadoc
API reference for the CatBoost Java packages.

%prep
%setup
%autopatch -p1
install -m 0644 %SOURCE1 catboost/jvm-packages/pom.xml
jni="%_libdir/catboost/libcatboost4j-prediction.so"
sed -i "s|@CATBOOST_JNI_LIBRARY@|$jni|" \
    catboost/jvm-packages/common/src/main/java/ai/catboost/common/NativeLib.java

pushd catboost/jvm-packages
for module in common catboost4j-prediction; do
    %pom_remove_dep javax.validation:validation-api "$module"
    %pom_remove_plugin :maven-gpg-plugin "$module"
    %pom_remove_plugin :nexus-staging-maven-plugin "$module"
    %pom_remove_plugin :maven-source-plugin "$module"
    %pom_remove_plugin :maven-javadoc-plugin "$module"
done
%pom_xpath_remove '/pom:project/pom:profiles' catboost4j-prediction
popd

%build
pushd catboost/jvm-packages
%mvn_package :catboost-common java-common
%mvn_package :catboost-prediction java
%mvn_package :catboost-java-reactor __noinstall
%mvn_build -s -- -DskipTests
popd

%cmake \
    -G Ninja \
    -DCMAKE_TOOLCHAIN_FILE="$PWD/build/toolchains/clang.toolchain" \
    -DCMAKE_LINKER_TYPE=LLD \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_INSTALL_LIBDIR=%_lib \
    -DCATBOOST_MAX_LINK_JOBS=1 \
    -DCATBOOST_COMPONENTS="app;libs;jvm-packages" \
    -DCATBOOST_SYSTEM_TOOLS=ON \
    -DCATBOOST_SYSTEM_INSTALL=ON \
    -DCATBOOST_LIBRARY_VERSION=%version \
    -DHAVE_CUDA=OFF
%cmake_build --target catboost catboostmodel catboost_train_interface \
    catboost4j-prediction model_ut

%install
%cmake_install
pushd catboost/jvm-packages
%mvn_install
popd

%check
%ctest -R '^model_ut$' --no-tests=error

jni="$PWD/%_cmake__builddir/catboost/jvm-packages/catboost4j-prediction"
jni="$jni/src/native_impl/libcatboost4j-prediction.so"
pushd catboost/jvm-packages
xmvn --offline verify -DfailIfNoTests=true -Dcatboost.native.library="$jni"
popd

%files
%doc LICENSE
%_bindir/catboost

%files -n libcatboostmodel%abiversion
%_libdir/libcatboostmodel.so.%abiversion
%_libdir/libcatboostmodel.so.%version

%files -n libcatboostmodel-devel
%dir %_includedir/catboost
%_includedir/catboost/c_api.h
%_includedir/catboost/model_calcer_wrapper.h
%_includedir/catboost/wrapped_calcer.h
%_libdir/libcatboostmodel.so

%files -n libcatboost%abiversion
%_libdir/libcatboost.so.%abiversion
%_libdir/libcatboost.so.%version

%files -n libcatboost-devel
%dir %_includedir/catboost
%_includedir/catboost/catboost_api.h
%_includedir/catboost/catboost_wrapper.h
%_libdir/libcatboost.so

%files java-common -f catboost/jvm-packages/.mfiles-java-common

%files java -f catboost/jvm-packages/.mfiles-java
%dir %_libdir/catboost
%_libdir/catboost/libcatboost4j-prediction.so

%files javadoc -f catboost/jvm-packages/.mfiles-javadoc

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.2.10-alt1
- Initial build for Sisyphus.
