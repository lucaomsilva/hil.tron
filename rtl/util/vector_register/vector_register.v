// Indexed vector of 32-bit registers.
// Entry i resets to INIT_VAL[32*i +: 32]. SIZE must be <= 2**INDEX_WIDTH.
// Writes and reads with an index >= SIZE are ignored (read returns 0).
module vector_register #(
    parameter integer SIZE = 1,
    parameter integer INDEX_WIDTH = 4,
    parameter [32*SIZE-1:0] INIT_VAL = {32 * SIZE{1'b0}}
) (
    input wire clk,
    input wire rst,

    input wire                   reg_en,
    input wire [INDEX_WIDTH-1:0] wr_index,
    input wire                   write_en,
    input wire [           31:0] data_in,

    input  wire [INDEX_WIDTH-1:0] rd_index,
    output wire [           31:0] data_out
);

  localparam IDLE = 1'b0;
  localparam SAVE = 1'b1;

  reg [INDEX_WIDTH-1:0] index_reg;
  reg state;

  wire save_en = (state == SAVE) && write_en;
  wire [31:0] entry[SIZE];

  assign data_out = (rd_index < SIZE) ? entry[rd_index] : 32'd0;

  always @(posedge clk or negedge rst) begin
    if (!rst) begin
      state     <= IDLE;
      index_reg <= {INDEX_WIDTH{1'b0}};
    end else begin
      case (state)
        IDLE: begin
          if (reg_en) begin
            state     <= SAVE;
            index_reg <= wr_index;
          end
        end
        SAVE: begin
          if (write_en) begin
            state <= IDLE;
          end
        end
        default: begin
          state <= IDLE;
        end
      endcase
    end
  end

  genvar i;
  generate
    for (i = 0; i < SIZE; i = i + 1) begin : g_entry
      reg [31:0] data_reg;
      assign entry[i] = data_reg;

      always @(posedge clk or negedge rst) begin
        if (!rst) begin
          data_reg <= INIT_VAL[32*i+:32];
        end else if (save_en && (index_reg == i)) begin
          data_reg <= data_in;
        end
      end
    end
  endgenerate

endmodule
