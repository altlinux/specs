%define _unpackaged_files_terminate_build 1
%define module java/compiler/instrumentation-util

Name: intellij-instrumentation-util
Version: 2026.3.0.1
Release: alt1

Summary: IntelliJ JPS bytecode instrumentation utilities
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/intellij-community
VCS: https://github.com/JetBrains/intellij-community.git

Source0: %name-%version.tar
Source1: utility.pom
Source2: java8.pom
Source3: check.tar
Patch0: %name-%version-system-asm.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.ow2.asm:asm)

%description
Bytecode instrumentation and class lookup utilities used by IntelliJ JPS.
The public classfile operations use system ASM types.

%package java8
Summary: IntelliJ JPS runtime image loader
Group: Development/Java

%description java8
The JRT class loader for locating classes in the modular JDK runtime image.

%prep
%setup -q -a3
%patch0 -p1
cp %SOURCE1 %module/pom.xml
cp %SOURCE2 %module-8/pom.xml
%pom_change_dep org.jetbrains.intellij.deps:asm-all org.ow2.asm:asm:9.11.1 %module

%build
mkdir -p build/core build/java8
archive_date=$(date -u --iso-8601=seconds --date="@$SOURCE_DATE_EPOCH")
find %module/src -name '*.java' -print0 | sort -z | xargs -0 \
    javac --release 8 -g -parameters -cp %_javadir/objectweb-asm/asm.jar \
    -d build/core
jar --create --file build/core.jar --date="$archive_date" \
    -C build/core . -C %module/resources .
find %module-8/src -name '*.java' -print0 | sort -z | xargs -0 \
    javac --release 8 -g -parameters -cp build/core.jar -d build/java8
jar --create --file build/java8.jar --date="$archive_date" \
    -C build/java8 . -C %module-8/resources .

%check
sh check/check.sh build/core.jar build/java8.jar %_javadir

%install
%mvn_file :java-compiler-instrumentation-util intellij-instrumentation-util
%mvn_file :java-compiler-instrumentation-util-java8 intellij-instrumentation-util-java8
%mvn_package :java-compiler-instrumentation-util-java8 java8
%mvn_artifact %module/pom.xml build/core.jar
%mvn_artifact %module-8/pom.xml build/java8.jar
%mvn_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%files java8 -f .mfiles-java8

%changelog
* Thu Dec 03 2026 Ivan Khanas <xeno@altlinux.org> 2026.3.0.1-alt1
- New version.

* Tue Oct 27 2026 Ivan Khanas <xeno@altlinux.org> 2026.2.3-alt1
- Initial build for ALT.
