async def alaitoc_shrine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if int(primary_player.get_number()) == int(og_num):
            player_num = int(primary_player.get_number())
            full_position = (player_num, planet_pos, unit_pos)
            if full_position in primary_player.allowed_units_alaitoc_shrine:
                if not primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    primary_player.ready_given_pos(planet_pos, unit_pos)
                    self.delete_reaction()
                    primary_player.allowed_units_alaitoc_shrine = []
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Unit already ready.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Invalid target for Alaitoc Shrine.")
