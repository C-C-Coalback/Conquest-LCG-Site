async def the_grand_plan(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                enemy_army = False
                for i in range(secondary_player.count_units_at_planet(planet_pos)):
                    if secondary_player.get_card_type_given_pos(planet_pos, i) == "Army":
                        enemy_army = True
                if not enemy_army:
                    if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                        self.grand_plan_active = True
                        primary_player.played_grand_plan = True
                        await self.send_update_message("The Grand Plan is active!")
                        primary_player.drammask_nane_check()
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only sacrifice units at a planet without an enemy army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
