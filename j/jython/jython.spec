%define _unpackaged_files_terminate_build 1

%global release_revision bdf480dcadc53cf9fe585b0bd204c893afb7b490

Name: jython
Version: 2.7.5
Release: alt1

Summary: Python interpreter for the Java virtual machine
License: PSF-2.0 and BSD-3-Clause and CNRI-Jython and Python-2.0
Group: Development/Java
URL: https://www.jython.org/
VCS: https://github.com/jython/jython.git
Source: %name-%version.tar
Patch0: jython-gradle-9.patch
Patch1: jython-release-properties.patch
Patch2: jython-gradle-test-order.patch
Patch3: jython-system-gradle.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: rpm-build-java-osgi
BuildRequires: xgradle
BuildRequires: mvn(com.carrotsearch:java-sizeof)
BuildRequires: mvn(com.github.jnr:jffi)
BuildRequires: mvn(com.github.jnr:jnr-constants)
BuildRequires: mvn(com.github.jnr:jnr-ffi)
BuildRequires: mvn(com.github.jnr:jnr-netdb)
BuildRequires: mvn(com.github.jnr:jnr-posix)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.ibm.icu:icu4j)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(io.netty:netty-buffer)
BuildRequires: mvn(io.netty:netty-codec)
BuildRequires: mvn(io.netty:netty-common)
BuildRequires: mvn(io.netty:netty-handler)
BuildRequires: mvn(io.netty:netty-resolver)
BuildRequires: mvn(io.netty:netty-transport)
BuildRequires: mvn(io.netty:netty-transport-native-unix-common)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires: mvn(jline:jline)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.antlr:antlr)
BuildRequires: mvn(org.antlr:antlr-runtime)
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-util)

%description
Jython implements Python 2.7 on the Java virtual machine. Applications can
embed the interpreter and use Java classes from Python code. This package
provides the upstream jython-slim artifact with system Java dependencies.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for Jython.

%prep
%setup
%autopatch -p1

sed -i '/^ensurepip\//d' CPythonLib.includes

%build
%gradle_publish -Pjython.sourceRevision=%release_revision

%install
%gradle_register
%gradle_register_javadoc
%gradle_install
cp -p lib-python/LICENSE.txt LICENSE-CPython.txt

%check
%gradle_check -Pjython.sourceRevision=%release_revision

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt LICENSE-CPython.txt

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 2.7.5-alt1
- Initial build for ALT.
