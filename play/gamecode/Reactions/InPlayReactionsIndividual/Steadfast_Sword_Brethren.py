async def steadfast_sword_brethren(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if planet_pos != og_pla or unit_pos != og_pos:
                if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Black Templars"):
                    primary_player.increase_health_of_unit_at_pos(planet_pos, unit_pos, 2, expiration="EOP")
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target Black Templars units.")
