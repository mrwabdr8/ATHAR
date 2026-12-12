// 1. Constraints

CREATE CONSTRAINT visitor_id IF NOT EXISTS
FOR (n:Visitor) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT site_id IF NOT EXISTS
FOR (n:Site) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT city_id IF NOT EXISTS
FOR (n:City) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT guide_id IF NOT EXISTS
FOR (n:Guide) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT guesthouse_id IF NOT EXISTS
FOR (n:Guesthouse) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT interest_id IF NOT EXISTS
FOR (n:Interest) REQUIRE n.id IS UNIQUE;

CREATE CONSTRAINT tour_id IF NOT EXISTS
FOR (n:Tour) REQUIRE n.id IS UNIQUE;


// 2. Cities

UNWIND [
    {id:'C001', name:'Hebron'},
    {id:'C002', name:'Bethlehem'},
    {id:'C003', name:'Jericho'},
    {id:'C004', name:'Nablus'}
] AS row
MERGE (c:City {id:row.id})
SET c.name = row.name;


// 3. Heritage Sites

UNWIND [
    {id:'S001', name:'Hebron Old City', city:'C001'},
    {id:'S002', name:'Ibrahimi Mosque', city:'C001'},
    {id:'S003', name:'Church of the Nativity', city:'C002'},
    {id:'S004', name:'Bethlehem Old City', city:'C002'},
    {id:'S005', name:'Tell es-Sultan', city:'C003'},
    {id:'S006', name:'Hisham Palace', city:'C003'},
    {id:'S007', name:'Nablus Old City', city:'C004'},
    {id:'S008', name:'Sebastia', city:'C004'}
] AS row

MATCH (c:City {id:row.city})
MERGE (s:Site {id:row.id})
SET s.name = row.name
MERGE (s)-[:LOCATED_IN]->(c);


// 4. Visitors

UNWIND [
    {id:'V001', name:'Ahmad Ali'},
    {id:'V002', name:'Sara Khaled'},
    {id:'V003', name:'Lina Omar'}
] AS row
MERGE (v:Visitor {id:row.id})
SET v.name = row.name;


// 5. Interests

UNWIND [
    {id:'I001', name:'History'},
    {id:'I002', name:'Architecture'},
    {id:'I003', name:'Religious Heritage'},
    {id:'I004', name:'Archaeology'},
    {id:'I005', name:'Local Markets'},
    {id:'I006', name:'Traditional Food'}
] AS row
MERGE (i:Interest {id:row.id})
SET i.name = row.name;


// 6. Visitor Interests

UNWIND [
    {visitor:'V001', interests:['I001','I002']},
    {visitor:'V002', interests:['I001','I003']},
    {visitor:'V003', interests:['I004','I005']}
] AS row

MATCH (v:Visitor {id:row.visitor})
UNWIND row.interests AS interestId
MATCH (i:Interest {id:interestId})
MERGE (v)-[:INTERESTED_IN]->(i);


// 7. Site Interests

UNWIND [
    {site:'S001', interests:['I001','I002','I005']},
    {site:'S002', interests:['I001','I002','I003']},
    {site:'S003', interests:['I001','I003']},
    {site:'S004', interests:['I001','I002','I005']},
    {site:'S005', interests:['I001','I004']},
    {site:'S006', interests:['I001','I002','I004']},
    {site:'S007', interests:['I001','I005','I006']},
    {site:'S008', interests:['I001','I004']}
] AS row

MATCH (s:Site {id:row.site})
UNWIND row.interests AS interestId
MATCH (i:Interest {id:interestId})
MERGE (s)-[:RELATED_TO]->(i);


// 8. Guides

UNWIND [
    {
        id:'G001',
        name:'Omar Hassan',
        city:'C001',
        sites:['S001','S002']
    },
    {
        id:'G002',
        name:'Yousef Ahmad',
        city:'C002',
        sites:['S003','S004']
    }
] AS row

MATCH (c:City {id:row.city})
MERGE (g:Guide {id:row.id})
SET g.name = row.name,
    g.languages = ['Arabic','English']

MERGE (g)-[:LOCATED_IN]->(c)

WITH g, row
UNWIND row.sites AS siteId
MATCH (s:Site {id:siteId})
MERGE (g)-[:COVERS]->(s);


// 9. Guesthouses

MATCH (c:City {id:'C001'})
MERGE (h:Guesthouse {id:'H001'})
SET h.name = 'Heritage Guesthouse'
MERGE (h)-[:LOCATED_IN]->(c);


// 10. Tours

UNWIND [
    {
        id:'T001',
        name:'Hebron Heritage Tour',
        guide:'G001',
        sites:['S001','S002']
    },
    {
        id:'T002',
        name:'Bethlehem Cultural Tour',
        guide:'G002',
        sites:['S003','S004']
    },
    {
        id:'T003',
        name:'Hebron Walking Tour',
        guide:'G001',
        sites:['S001','S002']
    }
] AS row

MATCH (g:Guide {id:row.guide})
MERGE (t:Tour {id:row.id})
SET t.name = row.name

MERGE (g)-[:OFFERS]->(t)

WITH t, row
UNWIND row.sites AS siteId
MATCH (s:Site {id:siteId})
MERGE (t)-[:INCLUDES]->(s);


// 11. Visitor History

UNWIND [
    {id:'VS001', visitor:'V001', site:'S001', date:'2026-10-15T09:30:00Z'},
    {id:'VS002', visitor:'V001', site:'S002', date:'2026-10-15T11:00:00Z'},
    {id:'VS003', visitor:'V002', site:'S003', date:'2026-11-10T09:30:00Z'},
    {id:'VS004', visitor:'V002', site:'S004', date:'2026-11-10T10:30:00Z'}
] AS row

MATCH (v:Visitor {id:row.visitor})
MATCH (s:Site {id:row.site})
MERGE (v)-[r:VISITED {visit_id:row.id}]->(s)
SET r.visited_at = datetime(row.date);


// 12. Nearby Sites

UNWIND [
    {a:'S001', b:'S002'},
    {a:'S003', b:'S004'},
    {a:'S005', b:'S006'},
    {a:'S007', b:'S008'}
] AS row

MATCH (a:Site {id:row.a})
MATCH (b:Site {id:row.b})
MERGE (a)-[r:NEAR]->(b)
SET r.demo = true;


// 13. Verify Nodes

MATCH (n)
RETURN labels(n) AS node_type,
       count(n) AS total;


// 14. Verify Relationships

MATCH ()-[r]->()
RETURN type(r) AS relationship_type,
       count(r) AS total;