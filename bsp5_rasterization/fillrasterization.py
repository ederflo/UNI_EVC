# Copyright TU Wien (2022) - EVC: Task5
# Institute of Computer Graphics and Algorithms.

import numpy as np
from numpy.matlib import repmat

from MeshVertex import MeshVertex
from Framebuffer import Framebuffer
from MeshVertex import MeshVertex

def fill_rasterization(mesh : MeshVertex, framebuffer : Framebuffer):
    """ applies the fill rasterization algorithm. Draws a mesh to the Framebuffer."""

    for i in range(mesh.faces.shape[0]):
        v1 = mesh.get_face(i).get_vertex(0)
        for j in range(mesh.faces[i][0]-1):
            i, j = np.array(i).reshape(np.asarray(i).size), np.array(j).reshape(np.asarray(j).size)

            v2 = mesh.get_face(i).get_vertex(j)
            v3 = mesh.get_face(i).get_vertex(j+1)
            draw_triangle(framebuffer, v1, v2, v3)


def line_eq(A : float, B : float, C : float, x : float, y : float) -> float:
    """defines the line equation described by the provided parameters and
        returns the distance of a point (x, y) to this line.
        A    ... line equation parameter 1
        B    ... line equation parameter 2
        C    ... line equation parameter 3
        x    ... x coordinate of point to test against the line
        y    ... y coordinate of point to test against the line
        res  ... distance of the point (x, y) to the line (A, B, C)."""

    ### STUDENT CODE
    # TODO 3:   Implement this function.
    # NOTE:     The following lines can be removed. They prevent the framework
    #           from crashing.

    res = A * x + B * y + C

    ### END STUDENT CODE


    return res

def draw_triangle(framebuffer : Framebuffer, v1 : MeshVertex, v2 : MeshVertex, v3 : MeshVertex):
    """ draws a triangle defined by v1,v2,v3 to the given framebuffer"""
    
    x1, y1, depth1 = v1.get_screen_coordinates()
    x2, y2, depth2 = v2.get_screen_coordinates()
    x3, y3, depth3 = v3.get_screen_coordinates()

    col1 = v1.get_color()
    col2 = v2.get_color()
    col3 = v3.get_color()

    # calc triangle area * 2
    a = ((x3-x1)*(y2-y1) - (x2-x1)*(y3-y1))

    if not np.isclose(a, 0):
        # Swap order of clockwise triangle to make them counter-clockwise
        if a < 0:
            t = x2
            x2 = x3 
            x3 = t

            t = y2
            y2 = y3
            y3 = t

            t = depth2
            depth2 = depth3
            depth3 = t

            t = col2
            col2 = col3
            col3 = t

        ### STUDENT CODE
        # TODO 3: Implement this function.
        # HINT:   Don't forget to implement the function lineEq!
        #         Read the instructions and tutorial.py for further explanations!
        # BONUS:  Solve this task without using loops.

        e1 = np.array([x3 - x2, y3 - y2])
        e2 = np.array([x1 - x3, y1 - y3])
        e3 = np.array([x2 - x1, y2 - y1])
        ne1 = np.array([-e1[1], e1[0]])
        ne2 = np.array([-e2[1], e2[0]])
        ne3 = np.array([-e3[1], e3[0]])
        C1 = -(ne1[0] * x2 + ne1[1] * y2)
        C2 = -(ne2[0] * x3 + ne2[1] * y3)
        C3 = -(ne3[0] * x1 + ne3[1] * y1)
        
        # for color (baryzentrische koordinaten)
        f1 = 1 / line_eq(ne1[0], ne1[1], C1, x1, y1)
        f2 = 1 / line_eq(ne2[0], ne2[1], C2, x2, y2)
        f3 = 1 / line_eq(ne3[0], ne3[1], C3, x3, y3)

        x_max = np.max([x1, x2, x3])
        x_min = np.min([x1, x2, x3])
        y_max = np.max([y1, y2, y3])
        y_min = np.min([y1, y2, y3])

        for w in range(framebuffer.width):
            for h in range(framebuffer.height):
                if (x_min <= w <= x_max and y_min <= h <= y_max):
                    O1 = line_eq(ne1[0], ne1[1], C1, w, h)
                    O2 = line_eq(ne2[0], ne2[1], C2, w, h)
                    O3 = line_eq(ne3[0], ne3[1], C3, w, h)
                    if (O1 <= 0 and O2 <= 0 and O3 <= 0):
                        alpha = line_eq(ne1[0], ne1[1], C1, w, h) * f1
                        beta = line_eq(ne2[0], ne2[1], C2, w, h) * f2
                        gamma = line_eq(ne3[0], ne3[1], C3, w, h) * f3     
                        color = MeshVertex.barycentric_mix(col1, col2, col3, alpha[0], beta[0], gamma[0])
                        depth = MeshVertex.barycentric_mix(np.array([depth1]), np.array([depth2]), np.array([depth3]), alpha, beta, gamma)
                        framebuffer.set_pixel(np.array([w]), np.array([h]), depth, color)

        ### END STUDENT CODE

