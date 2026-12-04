%define _unpackaged_files_terminate_build 1

Name: bazel-worker-api
Version: 0.0.11
Release: alt1

Summary: Protocol for Bazel persistent workers
License: Apache-2.0
Group: Development/Tools
URL: https://github.com/bazelbuild/bazel-worker-api
Vcs: https://github.com/bazelbuild/bazel-worker-api.git

Source: %name-%version.tar
Patch0: 0001-Keep-the-Java-worker-test-repository-in-the-root-module.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: protobuf-compiler
BuildRequires: xmvn-tools
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(com.google.errorprone:error_prone_annotations)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.google.protobuf:protobuf-java-util)
BuildRequires: mvn(com.google.truth:truth)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.objenesis:objenesis)

Requires: protobuf-bazel

%description
The bazel_worker_api Bazel module defines the protocol that build tools use
to receive work requests and return responses from persistent workers.

%package -n bazel-worker-java
Summary: Java handlers for Bazel persistent workers
Group: Development/Java
Requires: %name = %EVR
Requires: bazel-rules-java
Requires: bazel-rules-jvm-external
Requires: mvn(com.google.code.gson:gson)
Requires: mvn(com.google.errorprone:error_prone_annotations)
Requires: mvn(com.google.guava:guava)
Requires: mvn(com.google.protobuf:protobuf-java)
Requires: mvn(com.google.protobuf:protobuf-java-util)

%description -n bazel-worker-java
The bazel_worker_java module provides Java protocol classes and request
handlers for workers that use JSON or Protocol Buffers. This package also
provides the compiled Java library.

%prep
%setup
%patch0 -p1
# Upstream release.sh and the Bazel registry set these distribution versions.
sed -i 's/version = "0"/version = "%version"/' proto/MODULE.bazel java/MODULE.bazel
sed -i 's/bazel_dep(name = "bazel_worker_api")/bazel_dep(name = "bazel_worker_api", version = "%version")/;s|path = "../proto"|path = "../bazel_worker_api"|' java/MODULE.bazel

%build
mkdir -p build/generated build/classes
protoc -Iproto --java_out=build/generated proto/worker_protocol.proto
for gav in com.google.code.gson:gson com.google.errorprone:error_prone_annotations \
        com.google.guava:guava com.google.protobuf:protobuf-java \
        com.google.protobuf:protobuf-java-util; do
    xmvn-resolve "$gav" >> build/main-classpath
done
find java/src/main/java build/generated -name '*.java' -print | sort > build/sources
javac --release 21 -encoding UTF-8 -cp "$(paste -sd: build/main-classpath)" \
    -d build/classes @build/sources
jar --create --file build/bazel-worker-java.jar -C build/classes .

%install
for module in api java; do
    dir=%buildroot%_datadir/bazel/rules/bazel_worker_$module
    install -d "$dir"
    case "$module" in
        api) install -m644 proto/{BUILD.bazel,MODULE.bazel,MODULE.bazel.lock,worker_protocol.proto} "$dir/" ;;
        java) install -m644 java/{BUILD.bazel,MODULE.bazel,MODULE.bazel.lock} "$dir/"
              cp -a java/src "$dir/" ;;
    esac
done
install -Dm644 build/bazel-worker-java.jar %buildroot%_javadir/bazel-worker-java.jar

%check
cp build/main-classpath build/test-classpath
for gav in com.google.truth:truth junit:junit net.bytebuddy:byte-buddy \
        net.bytebuddy:byte-buddy-agent org.hamcrest:hamcrest \
        org.mockito:mockito-core org.objenesis:objenesis; do
    xmvn-resolve "$gav" >> build/test-classpath
done
classpath="build/bazel-worker-java.jar:$(paste -sd: build/test-classpath)"
mkdir -p build/test-classes
find java/src/test -name '*.java' -print | sort > build/test-sources
javac --release 21 -encoding UTF-8 -cp "$classpath" -d build/test-classes @build/test-sources
java -cp "build/test-classes:$classpath" org.junit.runner.JUnitCore \
    com.google.devtools.build.lib.worker.WorkRequestHandlerTest

%files
%doc LICENSE
%_datadir/bazel/rules/bazel_worker_api

%files -n bazel-worker-java
%_datadir/bazel/rules/bazel_worker_java
%_javadir/bazel-worker-java.jar

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 0.0.11-alt1
- Initial build for Sisyphus.
