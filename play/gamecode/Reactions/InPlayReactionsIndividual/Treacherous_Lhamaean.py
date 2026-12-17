async def treacherous_lhamaean(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        num, origin_planet, origin_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        if primary_player.number == game_update_string[1]:
            if origin_planet == planet_pos and origin_pos != unit_pos:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only sacrifice army units.")
