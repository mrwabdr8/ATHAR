// Query 1: Nearby Heritage Sites

MATCH (s:Site {id:'S001'})-[:NEAR]-(nearby:Site)
RETURN s.name AS site,
       nearby.name AS nearby_site;


// Query 2: Related Tour Guides

MATCH (g:Guide)-[:COVERS]->(s:Site {id:'S001'})
RETURN g.name AS guide,
       g.languages AS languages,
       s.name AS site;


// Query 3: Personalized Recommendations

MATCH (v:Visitor {id:'V001'})
      -[:INTERESTED_IN]->(i:Interest)
      <-[:INTERESTED_IN]-(other:Visitor)
      -[:VISITED]->(s:Site)

WHERE other <> v

AND NOT EXISTS {
    MATCH (v)-[:VISITED]->(s)
}

RETURN s.name AS recommended_site,
       count(DISTINCT i) AS shared_interests
ORDER BY shared_interests DESC;


// Query 4: Nearby Guesthouses

MATCH (s:Site {id:'S001'})
      -[:LOCATED_IN]->(c:City)
      <-[:LOCATED_IN]-(h:Guesthouse)

RETURN s.name AS site,
       c.name AS city,
       h.name AS guesthouse;


// Query 5: Most Visited Sites

MATCH (v:Visitor)-[r:VISITED]->(s:Site)
RETURN s.name AS site,
       count(r) AS total_visits
ORDER BY total_visits DESC;


// Query 6: Related Tours

MATCH (g:Guide)-[:OFFERS]->(t:Tour)
      -[:INCLUDES]->(s:Site {id:'S001'})

RETURN t.name AS tour,
       g.name AS guide,
       s.name AS site;


// Query 7: Graph Statistics

MATCH (n)
RETURN labels(n) AS node_type,
       count(n) AS total;


// Query 8: Indexes

SHOW INDEXES;


// Query 9: Constraints

SHOW CONSTRAINTS;