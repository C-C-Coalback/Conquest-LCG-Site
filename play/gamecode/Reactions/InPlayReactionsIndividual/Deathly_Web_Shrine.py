async def deathly_web_shrine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if game_update_string[1] == "1":
                player_being_hit = self.p1
            else:
                player_being_hit = self.p2
            if not player_being_hit.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    player_being_hit.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot target Elite units.")
