from ...Phases import DeployPhase

async def ambush(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.card_to_deploy and \
            (not self.omega_ambush_active or self.infested_planets[chosen_planet]) and \
            (not self.sanguinary_ambush_active or primary_player.check_for_warlord(chosen_planet)) and \
            (not primary_player.followers_of_asuryan_relevant or self.round_number != chosen_planet):
        self.planet_pos_to_deploy = int(game_update_string[1])
        card = self.card_to_deploy
        print("Trying to discount: ", card.get_name())
        self.discounts_applied = 0
        hand_dis = primary_player.search_hand_for_discounts(card.get_faction(), card.get_traits())
        hq_dis = primary_player.search_hq_for_discounts(card.get_faction(), card.get_traits(),
                                                        planet_chosen=chosen_planet, name_of_card=card.get_name())
        in_play_dis = primary_player.search_all_planets_for_discounts(card.get_traits(), card.get_faction(),
                                                                      name_of_card=card.get_name())
        same_planet_dis, same_planet_auto_dis = \
            primary_player.search_same_planet_for_discounts(card.get_faction(), self.planet_pos_to_deploy)
        num_termagants = 0
        if primary_player.gorzod_relevant:
            if card.get_faction() == "Astra Militarum" or card.get_faction() == "Space Marines":
                if card.get_cost() > 1:
                    warlord_planet, warlord_pos = primary_player.get_location_of_warlord()
                    primary_player.set_aiming_reticle_in_play(warlord_planet, warlord_pos, "green")
                    self.available_discounts += 1
        if card.get_name() == "Burrowing Trygon":
            num_termagants = primary_player.get_most_termagants_at_single_planet()
            self.discounts_applied += num_termagants
        self.available_discounts = hq_dis + in_play_dis + same_planet_dis + hand_dis + num_termagants
        print("Discounts", hq_dis, in_play_dis, same_planet_dis, hand_dis)
        self.discounts_applied += same_planet_auto_dis
        if self.available_discounts > self.discounts_applied:
            self.stored_mode = self.mode
            self.mode = "DISCOUNT"
            self.planet_aiming_reticle_position = int(game_update_string[1])
            self.planet_aiming_reticle_active = True
        else:
            primary_player.aiming_reticle_coords_hand = None
            await DeployPhase.deploy_card_routine(self, name, game_update_string[1],
                                                  discounts=self.discounts_applied)
            self.action_cleanup()
            self.planet_pos_to_deploy = -1
