// 1. CREATE

CREATE (s:Site:TestSite {
    id:'TEST_NEO4J',
    name:'Test Heritage Site'
})
RETURN s;


// 2. READ

MATCH (s:Site:TestSite {id:'TEST_NEO4J'})
RETURN s;


// 3. UPDATE

MATCH (s:Site:TestSite {id:'TEST_NEO4J'})
SET s.name = 'Updated Heritage Site'
RETURN s;


// 4. DELETE

MATCH (s:Site:TestSite {id:'TEST_NEO4J'})
DETACH DELETE s;


// 5. Verify Deletion

MATCH (s:Site {id:'TEST_NEO4J'})
RETURN count(s) AS remaining;