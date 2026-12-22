%define _unpackaged_files_terminate_build 1

Name: yacron4j
Version: 00.03
Release: alt1
 
Summary: Cron task scheduler for Java
License: Apache-2.0
Group: Development/Java
URL: https://sourceforge.net/projects/yacron4j/
VCS: https://git.code.sf.net/p/yacron4j/code
 
Source: %name-%version.tar
Patch0: 0001-bind-scheduled-future-result-type.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(joda-time:joda-time)
BuildRequires: mvn(org.prevayler:prevayler-core)
BuildRequires: mvn(org.prevayler:prevayler-factory)
Requires: joda-time
Requires: prevayler-core
Requires: prevayler-factory

%description
Java task scheduling library with cron expressions, time-zone handling
and persistence through Prevayler.

%prep
%setup -q
%autopatch -p1

%build
CLASSPATH=%_javadir/joda-time/joda-time.jar:%_javadir/prevayler/prevayler-core.jar:%_javadir/prevayler/prevayler-factory.jar
mkdir -p build/classes
find src/main/java -name '*.java' -print | LC_ALL=C sort > build/sources
javac --release 8 -encoding UTF-8 -cp "$CLASSPATH" -d build/classes @build/sources
jar --create --file build/%name.jar -C build/classes .

%install
install -Dpm 0644 build/%name.jar %buildroot%_javadir/%name.jar

%check
cat > build/CheckCron.java <<'JAVA'
import java.time.Instant;
import java.util.Date;
import java.util.TimeZone;
import org.quartzx.CronExpression;

public class CheckCron {
    public static void main(String[] args) throws Exception {
        CronExpression schedule = new CronExpression("0 30 9 ? * MON-FRI");
        schedule.setTimeZone(TimeZone.getTimeZone("UTC"));
        Date friday = Date.from(Instant.parse("2026-12-11T09:30:01Z"));
        Date monday = Date.from(Instant.parse("2026-12-14T09:30:00Z"));
        if (!monday.equals(schedule.getNextValidTimeAfter(friday))) {
            throw new AssertionError("Unexpected weekday schedule");
        }
    }
}
JAVA
java -cp %buildroot%_javadir/%name.jar build/CheckCron.java

%files
%doc LICENSE.txt docs/*.html
%_javadir/%name.jar

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 00.03-alt1
- Initial build for ALT.

