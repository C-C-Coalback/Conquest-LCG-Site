async def beastmasters_whip(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if primary_player.get_number() == game_update_string[1]:
                if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Creature"):
                    if not primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                        if not primary_player.get_ready_given_pos(planet_pos, unit_pos):
                            primary_player.ready_given_pos(planet_pos, unit_pos)
                            self.delete_reaction()
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target Elite units.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target Creature units.")
