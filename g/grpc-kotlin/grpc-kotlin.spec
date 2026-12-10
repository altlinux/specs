%define _unpackaged_files_terminate_build 1
%define compiler protoc-gen-grpc-kotlin
%define compiler_repo %_mavenrepolocal/repository/io/grpc/%compiler/%version

Name: grpc-kotlin
Version: 1.5.0
Release: alt2

Summary: Kotlin coroutine support and code generation for gRPC
License: Apache-2.0
Group: Development/Java
URL: https://github.com/grpc/grpc-kotlin
VCS: https://github.com/grpc/grpc-kotlin.git

Source0: %name-%version.tar
Patch0: 0001-Build-gRPC-Kotlin-with-system-dependencies.patch
Patch1: 0002-Clean-up-in-process-resources-in-tests.patch
Patch2: 0003-Assert-grpc-trailer-with-nullability.patch
Patch3: 0004-Align-unary-RPC-tests-with-gRPC-Java.patch
Patch4: 0005-Resolve-the-Kotlin-JVM-plugin-through-xgradle.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: protobuf-compiler
BuildRequires: libprotobuf-devel
BuildRequires: protoc-gen-grpc-java
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(io.grpc:grpc-stub)
BuildRequires: mvn(io.grpc:grpc-protobuf)
BuildRequires: mvn(io.grpc:grpc-inprocess)
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(javax.annotation:javax.annotation-api)
BuildRequires: mvn(com.squareup:kotlinpoet-jvm)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.truth:truth)
BuildRequires: mvn(com.google.truth.extensions:truth-proto-extension)
BuildRequires: mvn(junit:junit)

BuildArch: noarch

%description
gRPC Kotlin provides coroutine-based clients and servers for gRPC Java.

%package stub
Summary: Kotlin coroutine stubs for gRPC
Group: Development/Java

%description stub
The Kotlin runtime used by generated coroutine stubs and services.

%package -n %compiler
Summary: Kotlin gRPC code generator for the Protocol Buffers compiler
Group: Development/Java
Requires: java-21-openjdk-headless

%description -n %compiler
A protoc plug-in that generates Kotlin coroutine clients and servers for
gRPC services defined in Protocol Buffers schemas.

%prep
%setup
%autopatch -p1

%mvn_package io.grpc:grpc-kotlin-stub stub
%mvn_package io.grpc:%compiler compiler

%build
LC_ALL=C.UTF-8 %gradle_publish -p gradle/altlinux \
    -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk

%install
%gradle_register --artifacts=grpc-kotlin-stub
%mvn_artifact %compiler_repo/%compiler-%version.pom
%mvn_artifact io.grpc:%compiler:jar:jdk8:%version \
    %compiler_repo/%compiler-%version-jdk8.jar
%gradle_install

install -d %buildroot%_bindir
cat > %buildroot%_bindir/%compiler <<'EOF'
#!/bin/sh
exec %_jvmdir/jre-21-openjdk/bin/java -jar %_javadir/%name/%compiler-jdk8.jar "$@"
EOF
chmod 0755 %buildroot%_bindir/%compiler

%check
LC_ALL=C.UTF-8 %gradle_check -p gradle/altlinux \
    -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk
%_jvmdir/java-21-openjdk/bin/java \
    -jar %buildroot%_javadir/%name/%compiler-jdk8.jar < /dev/null

%files stub -f .mfiles-stub
%doc LICENSE

%files -n %compiler -f .mfiles-compiler
%_bindir/%compiler
%doc LICENSE

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.5.0-alt2
- Fix FTBFS: resolve the system Kotlin Gradle plugin without its former version pin.

* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.5.0-alt1
- Initial build for ALT.
