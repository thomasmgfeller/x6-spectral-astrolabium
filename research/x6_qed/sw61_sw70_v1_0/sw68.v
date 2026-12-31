// X6-QED SW68. Two disjoint local combinational datapaths.
// Low-index byte first. Earliest symbol in bits 7:6 of each output byte.
// External ports are internal buses, not FPGA pin assignments.
module sw68 (
    input [239:0] a_code,  // 5 lanes x 8 samples x 6 bits; earliest sample LSB
    output [79:0] a_wire,
    input [19:0] c_bits,   // 5 lanes x 4 samples, earliest in bit 0 per nibble
    input [14:0] c_before, // {sticky error, run length} per lane
    output [14:0] c_after
);
    function [1:0] classify(input [5:0] c);
        classify = c <= 1 ? 0 : c <= 35 ? 1 : c <= 39 ? 2 : 3;
    endfunction

    function [2:0] step_c(input [2:0] prev, input bit_in);
        reg [1:0] len;
        begin
            len = prev[1:0];
            if (bit_in)
                step_c = {prev[2] | (len == 3), (len == 3 ? len : len + 2'd1)};
            else
                step_c = {prev[2] | (len == 1), 2'd0};
        end
    endfunction

    genvar i, j, k;
    generate
        for (i=0; i<40; i=i+1) begin: a
            assign a_wire[8*(i/4)+6-2*(i%4) +: 2] = classify(a_code[6*i +: 6]);
        end
        for (j=0; j<5; j=j+1) begin: c
            wire [2:0] state [0:4];
            assign state[0] = c_before[3*j +: 3];
            for (k=0; k<4; k=k+1) begin: advance
                assign state[k+1] = step_c(state[k], c_bits[4*j+k]);
            end
            assign c_after[3*j +: 3] = state[4];
        end
    endgenerate
endmodule
