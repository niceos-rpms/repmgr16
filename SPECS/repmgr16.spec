%global srcname repmgr
%global _pg16basedir %{_usr}/pgsql/16

Name:           repmgr16
Version:        5.5.0
Release:        1%{?dist}
Summary:        Utility for managing replication and failover in PostgreSQL clusters
Summary(ru):    Утилита для управления репликацией и переключения ролей в кластерах PostgreSQL

License:        GPL-3.0-or-later
URL:            https://repmgr.org
Source0:        https://github.com/EnterpriseDB/repmgr/releases/download/v%{version}/repmgr-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  Linux-PAM-devel
BuildRequires:  cpio
BuildRequires:  cyrus-sasl
BuildRequires:  krb5-devel
BuildRequires:  libedit-devel
BuildRequires:  openldap
BuildRequires:  postgresql16-devel

Requires:       cyrus-sasl
Requires:       krb5
Requires:       libedit
Requires:       openldap
Requires:       openssl
Requires:       postgresql16
Requires:       readline
Requires:       zlib

%description
repmgr is a toolkit for managing replication and role switching in PostgreSQL
clusters. It helps automate monitoring, recovery, and planned switchover or
failover operations between primary and standby servers. repmgr16 is built for
use with PostgreSQL 16.

%description -l ru
repmgr — это набор инструментов для управления репликацией и переключением ролей
в кластерах PostgreSQL. Он помогает автоматизировать мониторинг, восстановление,
а также плановое переключение и аварийный failover между основным и резервным
серверами. repmgr16 — сборка для PostgreSQL 16.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
export PG_CONFIG=%{_pg16basedir}/bin/pg_config
%configure
%make_build

%install
%make_install %{?_smp_mflags}

%files
%exclude %dir %{_libdir}/debug
%{_pg16basedir}/bin/*
%{_pg16basedir}/lib/*
%{_pg16basedir}/share/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 5.5.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
