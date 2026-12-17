async def banner_of_the_ashen_sky(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if primary_player.get_card_given_pos(planet_pos, unit_pos).valid_target_ashen_banner:
                primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 2, expiration="NEXT")
                card_name = primary_player.get_name_given_pos(planet_pos, unit_pos)
                await self.send_update_message(card_name + " gained +2 ATK from Banner!")
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot target that unit.")
