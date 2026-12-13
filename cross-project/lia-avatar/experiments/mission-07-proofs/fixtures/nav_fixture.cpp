#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <vector>
#include "Recast.h"
#include "DetourNavMesh.h"
#include "DetourNavMeshBuilder.h"
#include "DetourNavMeshQuery.h"

struct Floor {
    std::vector<float> verts;
    std::vector<int> tris;
    void add(float x0, float z0, float x1, float z1) {
        int offset = static_cast<int>(verts.size() / 3);
        verts.insert(verts.end(), {x0, 0, z0, x0, 0, z1, x1, 0, z1, x1, 0, z0});
        tris.insert(tris.end(), {offset, offset+1, offset+2, offset, offset+2, offset+3});
    }
};

void require(bool okay, const char* stage) {
    if (!okay) {
        std::cerr << "failed at " << stage << '\n';
        std::exit(2);
    }
}

bool check(const char* scenario, bool open, float radius) {
    Floor floor;
    floor.add(0, 0, 4, 4);
    floor.add(5, 0, 9, 4);
    if (open) floor.add(4, 1.55f, 5, 2.45f);

    rcContext ctx(false);
    rcConfig cfg{};
    cfg.cs = .05f;
    cfg.ch = .05f;
    cfg.walkableSlopeAngle = 45;
    cfg.walkableHeight = static_cast<int>(std::ceil(1.75f / cfg.ch));
    cfg.walkableClimb = static_cast<int>(std::floor(.3f / cfg.ch));
    cfg.walkableRadius = static_cast<int>(std::ceil(radius / cfg.cs));
    cfg.maxEdgeLen = 240;
    cfg.maxSimplificationError = 1.3f;
    cfg.maxVertsPerPoly = 6;
    rcCalcBounds(floor.verts.data(), floor.verts.size() / 3, cfg.bmin, cfg.bmax);
    cfg.bmin[1] = -.1f;
    cfg.bmax[1] = 2;
    rcCalcGridSize(cfg.bmin, cfg.bmax, cfg.cs, &cfg.width, &cfg.height);
    rcHeightfield field;
    require(rcCreateHeightfield(&ctx, field, cfg.width, cfg.height, cfg.bmin, cfg.bmax, cfg.cs, cfg.ch), "heightfield");
    int n = static_cast<int>(floor.tris.size() / 3);
    std::vector<unsigned char> areas(n, RC_NULL_AREA);
    rcMarkWalkableTriangles(&ctx, cfg.walkableSlopeAngle, floor.verts.data(), floor.verts.size()/3,
                            floor.tris.data(), n, areas.data());
    require(rcRasterizeTriangles(&ctx, floor.verts.data(), floor.verts.size()/3, floor.tris.data(),
                                 areas.data(), n, field, cfg.walkableClimb), "rasterize");
    rcFilterLedgeSpans(&ctx, cfg.walkableHeight, cfg.walkableClimb, field);
    rcFilterWalkableLowHeightSpans(&ctx, cfg.walkableHeight, field);
    rcCompactHeightfield compact;
    require(rcBuildCompactHeightfield(&ctx, cfg.walkableHeight, cfg.walkableClimb, field, compact), "compact");
    require(rcErodeWalkableArea(&ctx, cfg.walkableRadius, compact), "erode");
    require(rcBuildDistanceField(&ctx, compact), "distance");
    require(rcBuildRegions(&ctx, compact, 0, 0, 0), "regions");
    rcContourSet contours;
    require(rcBuildContours(&ctx, compact, cfg.maxSimplificationError, cfg.maxEdgeLen, contours), "contours");
    rcPolyMesh mesh;
    require(rcBuildPolyMesh(&ctx, contours, cfg.maxVertsPerPoly, mesh), "poly mesh");
    for (int i = 0; i < mesh.npolys; ++i) mesh.flags[i] = 1;

    dtNavMeshCreateParams params{};
    params.verts = mesh.verts;
    params.vertCount = mesh.nverts;
    params.polys = mesh.polys;
    params.polyAreas = mesh.areas;
    params.polyFlags = mesh.flags;
    params.polyCount = mesh.npolys;
    params.nvp = mesh.nvp;
    params.walkableHeight = 1.75f;
    params.walkableRadius = radius;
    params.walkableClimb = .3f;
    params.cs=cfg.cs;
    params.ch=cfg.ch;
    for (int i=0; i<3; ++i) {
        params.bmin[i]=mesh.bmin[i];
        params.bmax[i]=mesh.bmax[i];
    }
    unsigned char* data = nullptr;
    int dataSize = 0;
    require(dtCreateNavMeshData(&params, &data, &dataSize), "serialize navmesh");
    std::unique_ptr<dtNavMesh, decltype(&dtFreeNavMesh)> nav(dtAllocNavMesh(), dtFreeNavMesh);
    require(nav && dtStatusSucceed(nav->init(data, dataSize, DT_TILE_FREE_DATA)), "init navmesh");
    std::unique_ptr<dtNavMeshQuery, decltype(&dtFreeNavMeshQuery)> query(dtAllocNavMeshQuery(), dtFreeNavMeshQuery);
    require(query && dtStatusSucceed(query->init(nav.get(), 128)), "init query");
    dtQueryFilter filter;
    float a[3] = {2, 0, 2}, b[3] = {7, 0, 2}, delta[3] = {.2f, .5f, .2f};
    float nearA[3], nearB[3];
    dtPolyRef start = 0, end = 0;
    require(dtStatusSucceed(query->findNearestPoly(a, delta, &filter, &start, nearA)) && start, "start");
    require(dtStatusSucceed(query->findNearestPoly(b, delta, &filter, &end, nearB)) && end, "goal");
    std::array<dtPolyRef, 64> corridor{};
    int count = 0;
    dtStatus status = query->findPath(start, end, nearA, nearB, &filter, corridor.data(), &count, corridor.size());
    require(dtStatusSucceed(status) && count > 0 && !dtStatusDetail(status, DT_BUFFER_TOO_SMALL), "path");
    bool partial = dtStatusDetail(status, DT_PARTIAL_RESULT);
    bool reached = corridor[count-1] == end && !partial;
    std::cout << scenario << " radius_m=" << radius << " polys=" << mesh.npolys
              << " query_success=true partial=" << std::boolalpha << partial
              << " reaches_goal=" << reached << '\n';
    return reached;
}

int main() {
    bool positive = check("open-small", true, .2f);
    bool closed = check("closed-small", false, .2f);
    bool large = check("open-large", true, .55f);
    return positive && !closed && !large ? 0 : 1;
}
